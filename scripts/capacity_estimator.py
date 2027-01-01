#!/usr/bin/env python3
"""
Capacity, Egress, Tier & Unit-Economics Range Estimator (Zero Dependencies)
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Two ways to use it:
  online service:  --mau 25000 ...
  event or site:   --visitors 5000 --days 2 --hours 8 --station "Desk:4:10" ...

Both give traffic, storage and a server size (vCPU / memory / disk). The event
mode also works out whether the desks can physically serve that many people.

The sizes and USD bands come from rules of thumb written in this file, not from
provider price lists or measurements. Confirm with a load test and real quotes.
"""

from __future__ import annotations

import argparse
import datetime
import json
import math
import sys
from typing import Any


SIZES_VCPU = (2, 4, 8, 16, 32, 64, 128)
SIZES_RAM = (4, 8, 16, 32, 64, 128, 256, 512)
SIZES_DISK = (40, 80, 160, 320, 640, 1000, 2000, 4000, 8000, 16000)
RPS_PER_VCPU = 50.0  # cautious figure for ordinary pages that read and write a database
DESK_USE = 0.85  # people arrive unevenly, so a desk is never busy every minute


def _round_up(value: float, steps: tuple[int, ...]) -> int:
    return next((s for s in steps if s >= value), int(math.ceil(value / steps[-1]) * steps[-1]))


def size_server(busiest_rps: float, db_gb: float, files_gb: float, open_screens: int = 0) -> dict[str, Any]:
    """One machine that runs the web server, application, database and jobs."""
    app = busiest_rps / RPS_PER_VCPU
    vcpu = _round_up(1 + app * 1.5, SIZES_VCPU)
    ram = _round_up((1.5 + math.ceil(app) * 0.75 + max(1.0, min(db_gb * 0.25, 64.0)) + open_screens * 0.0005) * 1.3, SIZES_RAM)
    disk = _round_up(45 + db_gb * 3 + files_gb * 1.2, SIZES_DISK)
    return {
        "vcpu": vcpu,
        "ram_gb": ram,
        "disk_gb": disk,
        "test_server": {"vcpu": 2, "ram_gb": 4, "disk_gb": 40},
        "too_big_for_one_server": vcpu > 32,
        "how": f"{RPS_PER_VCPU:.0f} requests/s per vCPU, 1.5x for database work, 30% spare memory, disk 3x database for indexes, logs and local copies",
    }


def parse_station(value: str) -> dict[str, Any]:
    """'Doctor:5:45' = each visitor needs 5 minutes there and there are 45 desks."""
    parts = value.rsplit(":", 2)
    try:
        name, minutes, desks = parts[0].strip(), float(parts[1]), int(parts[2])
    except (IndexError, ValueError):
        raise ValueError(f"station '{value}' must look like Name:minutes:desks, for example Doctor:5:45") from None
    if not name or minutes <= 0 or desks < 0:
        raise ValueError(f"station '{value}': minutes must be above 0 and desks 0 or more")
    return {"name": name, "minutes": minutes, "desks": desks}


def estimate_event(
    visitors: int,
    days: float,
    hours_per_day: float,
    stations: list[dict[str, Any]] | None = None,
    requests_per_visitor: float = 30.0,
    staff_devices: int = 0,
    record_kb_per_visitor: float = 40.0,
    files_mb_per_visitor: float = 0.0,
    busiest_hour: float = 2.0,
    messages_per_visitor: float = 0.0,
    price_per_message: float = 0.0,
    currency: str = "USD",
    team_size: int = 2,
    sensitive_data: bool = False,
    regulated: bool = False,
) -> dict[str, Any]:
    if visitors <= 0 or days <= 0 or not 0 < hours_per_day <= 24:
        raise ValueError("visitors and days must be above 0, and hours between 0 and 24")
    if min(requests_per_visitor, staff_devices, record_kb_per_visitor, files_mb_per_visitor, messages_per_visitor, price_per_message) < 0:
        raise ValueError("numbers cannot be negative")
    if busiest_hour < 1:
        raise ValueError("busiest-hour must be 1 or more")
    per_day = visitors / days
    per_hour = per_day / hours_per_day
    rush = per_hour * busiest_hour
    # Inside the busiest hour people still come in waves (x3); each staff screen refreshes every 5 s.
    busiest_rps = rush * requests_per_visitor / 3600 * 3 + staff_devices * 0.2
    db_gb = round(visitors * record_kb_per_visitor * 2.2 / 1024**2, 2)
    files_gb = round(visitors * files_mb_per_visitor / 1024, 2)

    desks = []
    for s in stations or []:
        one_desk_per_day = hours_per_day * 60 / s["minutes"] * DESK_USE
        can_serve = math.floor(s["desks"] * one_desk_per_day)
        full_speed = s["desks"] * 60 / s["minutes"]  # people per hour with every desk busy
        queue = max(0, math.ceil(rush - full_speed))
        desks.append({
            **s,
            "can_serve_per_day": can_serve,
            "people_per_day": math.ceil(per_day),
            "desks_needed": math.ceil(per_day / one_desk_per_day),
            "enough": can_serve >= per_day,
            "spare_percent": round((can_serve / per_day - 1) * 100),
            "queue_after_busiest_hour": queue,
            "wait_minutes_after_busiest_hour": round(queue / full_speed * 60) if full_speed else None,
            "minutes_available": round(s["desks"] * hours_per_day * 60 * DESK_USE / per_day, 1),
        })
    tier = 3 if regulated or team_size > 15 else (2 if sensitive_data or team_size >= 4 or visitors >= 10_000 else 1)
    return {
        "provenance": {"status": "Estimate from rules of thumb. Confirm with a load test.", "generated_date": datetime.date.today().isoformat()},
        "tier": tier,
        "people": {"total": visitors, "per_day": math.ceil(per_day), "per_hour": math.ceil(per_hour), "busiest_hour": math.ceil(rush)},
        "stations": desks,
        "busiest_rps": round(busiest_rps, 1),
        "load_test_rps": round(busiest_rps * 2, 1),
        "storage_gb": {"database": db_gb, "files": files_gb},
        "server": size_server(busiest_rps * 2, db_gb, files_gb, staff_devices),
        "messages": {"count": math.ceil(visitors * messages_per_visitor), "cost": round(visitors * messages_per_visitor * price_per_message, 2), "currency": currency},
    }


def server_lines(server: dict[str, Any]) -> list[str]:
    test = server["test_server"]
    lines = [
        "| Server | vCPU | Memory | Disk |",
        "|---|---|---|---|",
        f"| Live (with spare room for busy hours) | {server['vcpu']} | {server['ram_gb']} GB | {server['disk_gb']} GB SSD |",
        f"| Test copy | {test['vcpu']} | {test['ram_gb']} GB | {test['disk_gb']} GB SSD |",
        "",
        f"How it was worked out: {server['how']}.",
    ]
    if server["too_big_for_one_server"]:
        lines.append("This is too much for one machine: split the database and the application.")
    return lines


def waiting(station: dict[str, Any]) -> str:
    count, minutes = station["queue_after_busiest_hour"], station["wait_minutes_after_busiest_hour"]
    if not station["desks"]:
        return "nobody can be served"
    return f"{count:,} people, about {minutes} min" if count and minutes is not None else "-"


def format_event(res: dict[str, Any]) -> str:
    p, m = res["people"], res["messages"]
    lines = [
        "## Event estimate",
        f"{res['provenance']['status']} Date: {res['provenance']['generated_date']}. Tier {res['tier']}.",
        "",
        f"- People: {p['total']:,} in total, {p['per_day']:,} per day, {p['per_hour']:,} per hour, {p['busiest_hour']:,} in the busiest hour",
        f"- Busiest load: {res['busiest_rps']} requests per second (load test at {res['load_test_rps']})",
        f"- Storage: {res['storage_gb']['database']} GB database, {res['storage_gb']['files']} GB files",
    ]
    if m["count"]:
        lines.append(f"- Messages: {m['count']:,}, cost {m['currency']} {m['cost']:,.2f}")
    lines += [""] + server_lines(res["server"])
    if res["stations"]:
        lines += ["", "### Can the desks serve everyone?", "| Desk | Minutes each | Desks | Can serve per day | People per day | Desks needed | Enough? | Waiting after the busiest hour |", "|---|---|---|---|---|---|---|---|"]
        lines += [f"| {s['name']} | {s['minutes']:g} | {s['desks']} | {s['can_serve_per_day']:,} | {s['people_per_day']:,} | {s['desks_needed']} | {'NO' if not s['enough'] else 'Yes' if s['spare_percent'] >= 5 else 'JUST, no spare'} | {waiting(s)} |" for s in res["stations"]]
        for s in res["stations"]:
            if not s["enough"]:
                lines.append(f"\n**Tell the user:** {s['desks']} {s['name']} desks cannot see everyone. They need {s['desks_needed']} desks, more days or hours, or {s['minutes_available']:g} minutes per person. Software cannot fix this.")
            elif s["spare_percent"] < 5:
                lines.append(f"\n**Tell the user:** {s['desks']} {s['name']} desks are only just enough. If some are absent or slow, people will be left at the end of the day. Plan at least 10% more.")
            if s["enough"] and (s["wait_minutes_after_busiest_hour"] or 0) >= 15:
                lines.append(f"\n**Tell the user:** if people come in a rush, about {s['queue_after_busiest_hour']:,} will be waiting for {s['name']}, up to {s['wait_minutes_after_busiest_hour']} minutes. Spreading arrivals (groups or villages by time) helps more than software.")
    return "\n".join(lines)


def estimate_capacity(
    mau: int,
    dau_ratio: float = 0.25,
    req_per_dau: float = 40.0,
    read_ratio: float = 0.85,
    avg_payload_kb: float = 12.0,
    media_mb_per_dau_month: float = 2.0,
    record_kb_per_write: float = 2.0,
    burst_multiplier: float = 6.0,
    ai_calls_per_dau: float = 0.0,
    ai_cost_per_1k_calls: float = 3.0,
    team_size: int = 2,
    regulated: bool = False,
    region: str = "us-east / eu-central (est.)",
    sensitive_data: bool = False,
) -> dict[str, Any]:
    if mau <= 0:
        raise ValueError("mau must be > 0")
    if not (0.0 < dau_ratio <= 1.0):
        raise ValueError("dau_ratio must be in (0, 1]")
    if not (0.0 <= read_ratio <= 1.0):
        raise ValueError("read_ratio must be in [0, 1]")
    if burst_multiplier < 1.0:
        raise ValueError("burst_multiplier must be >= 1.0")

    dau = max(1, round(mau * dau_ratio))
    daily_requests = dau * req_per_dau
    avg_rps = daily_requests / 86400.0
    # Peak daytime hour typically concentrates ~2.5x average RPS
    peak_rps = avg_rps * 2.5
    burst_rps = peak_rps * burst_multiplier

    low_rps = round(avg_rps * 0.5, 2)
    exp_rps = round(peak_rps, 2)
    bst_rps = round(burst_rps, 2)

    write_ratio = 1.0 - read_ratio
    daily_writes = daily_requests * write_ratio
    # Factor 2.2x for indexes, WAL overhead, and bloat
    structured_gb_yr1 = round((daily_writes * 365.0 * record_kb_per_write * 2.2) / (1024.0 * 1024.0), 2)
    structured_gb_yr3 = round(structured_gb_yr1 * 3.5, 2)

    # Media stored + viewed egress (assume 3x read amplification before CDN; CDN absorbs ~75%)
    media_gb_yr1 = round((dau * media_mb_per_dau_month * 12.0) / 1024.0, 2)
    media_gb_yr3 = round(media_gb_yr1 * 3.5, 2)

    api_egress_gb_mo = (daily_requests * 30.0 * avg_payload_kb * 0.35) / (1024.0 * 1024.0)  # compressed ~35%
    media_origin_egress_gb_mo = (dau * media_mb_per_dau_month * 3.0 * 0.25) / 1024.0  # 75% CDN cache hit
    total_egress_gb_mo = round(api_egress_gb_mo + media_origin_egress_gb_mo, 2)

    # Rough DB pool sizing (Little's law assuming 25ms avg DB time + headroom)
    db_conns_expected = max(10, min(200, int(math.ceil(peak_rps * 0.05 * 4) + 10)))
    db_conns_burst = max(20, min(500, int(math.ceil(burst_rps * 0.05 * 4) + 15)))

    # Project Tier classification
    if regulated or dau >= 500_000 or team_size > 15:
        tier = 3
        tier_label = "Tier 3 (High-Scale / Regulated)"
    elif sensitive_data or dau >= 10_000 or team_size >= 4 or burst_rps >= 250:
        tier = 2
        tier_label = "Tier 2 (Production / Growth)"
    else:
        tier = 1
        tier_label = "Tier 1 (MVP / Early)"

    # Monthly cost range band estimator (conservative ranges incl. staging/backups/logs)
    def cost_band(scale_factor: float) -> dict[str, Any]:
        scaled_mau = mau * scale_factor
        scaled_dau = dau * scale_factor
        scaled_peak_rps = peak_rps * scale_factor
        scaled_egress = total_egress_gb_mo * scale_factor
        scaled_db_gb = max(5.0, structured_gb_yr1 * scale_factor)
        scaled_media_gb = media_gb_yr1 * scale_factor

        # Compute (prod + staging)
        compute_base = 15.0 if scaled_peak_rps < 15 else (60.0 if scaled_peak_rps < 150 else 220.0 + scaled_peak_rps * 0.4)
        # DB + backups/DR
        db_base = 15.0 if scaled_db_gb < 20 and scaled_peak_rps < 20 else (75.0 + scaled_db_gb * 0.25 if scaled_peak_rps < 200 else 300.0 + scaled_db_gb * 0.35)
        # Cache / Queue
        cache_base = 0.0 if scaled_peak_rps < 15 else (25.0 if scaled_peak_rps < 200 else 120.0)
        # Storage + Egress (assuming R2/CDN low egress vs cloud S3 egress range)
        storage_low = scaled_media_gb * 0.015 + scaled_egress * 0.01
        storage_high = scaled_media_gb * 0.025 + scaled_egress * 0.09
        # Observability & Logs + Email/Auth SaaS overhead
        ops_saas = 10.0 + (scaled_mau / 10_000.0) * 18.0
        # AI LLM calls
        ai_monthly = (scaled_dau * 30.0 * ai_calls_per_dau / 1000.0) * ai_cost_per_1k_calls

        infra_expected = compute_base + db_base + cache_base + (storage_low + storage_high) / 2.0 + ops_saas + ai_monthly
        low = round(max(15.0, (compute_base + db_base + cache_base + storage_low + ops_saas * 0.6 + ai_monthly * 0.7) * 0.75), 2)
        high = round((compute_base + db_base + cache_base + storage_high + ops_saas * 1.4 + ai_monthly * 1.6) * 1.35, 2)
        exp = round(infra_expected, 2)
        per_1k_mau_exp = round((exp / max(1.0, scaled_mau)) * 1000.0, 2)
        return {
            "scale": f"{int(scale_factor)}x",
            "mau": int(scaled_mau),
            "monthly_usd_low": low,
            "monthly_usd_expected": exp,
            "monthly_usd_high": high,
            "ai_monthly_usd_expected": round(ai_monthly, 2),
            "cost_per_1k_mau_usd": per_1k_mau_exp,
        }

    economics = [cost_band(1), cost_band(10), cost_band(100)]

    # Identify primary bottleneck & top sensitivity drivers
    drivers: list[tuple[float, str]] = []
    ai_1x = economics[0]["ai_monthly_usd_expected"]
    if ai_1x > 0:
        drivers.append((ai_1x * 3.0, "AI/LLM token consumption (enforce per-user quotas + semantic cache + model routing)"))
    if total_egress_gb_mo > 100:
        drivers.append((total_egress_gb_mo * 0.5, "Media/API egress bandwidth (use CDN + zero-egress R2 + presigned uploads)"))
    if write_ratio >= 0.35:
        drivers.append((burst_rps * 2.0, "Write-heavy DB IOPS & lock contention (indexing, batching, connection pooling)"))
    else:
        drivers.append((burst_rps * 1.5, "DB read CPU & connection pool under burst (HTTP/CDN cache + Valkey + PgBouncer)"))
    if structured_gb_yr3 > 200:
        drivers.append((structured_gb_yr3 * 0.4, "Unbounded table growth (time/tenant partitioning + cold Parquet archival)"))

    drivers.sort(key=lambda x: x[0], reverse=True)
    bottleneck = drivers[0][1] if drivers else "DB connection pool & unindexed queries under burst"
    sensitivity = [d[1] for d in drivers[:3]]

    return {
        "provenance": {
            "status": "Assumed (rules of thumb, not provider prices — get quotes and load test before launch)",
            "generated_date": datetime.date.today().isoformat(),
            "region": region,
        },
        "inputs": {
            "mau": mau,
            "dau": dau,
            "dau_ratio": dau_ratio,
            "req_per_dau": req_per_dau,
            "read_write_ratio": f"{int(round(read_ratio * 100))}:{int(round(write_ratio * 100))}",
            "burst_multiplier": burst_multiplier,
            "team_size": team_size,
            "regulated": regulated,
        },
        "tier": {"number": tier, "label": tier_label},
        "traffic_rps": {"low": low_rps, "expected_peak": exp_rps, "burst": bst_rps},
        "storage_gb": {
            "structured_yr1": structured_gb_yr1,
            "structured_yr3": structured_gb_yr3,
            "media_yr1": media_gb_yr1,
            "media_yr3": media_gb_yr3,
        },
        "egress_gb_per_month": total_egress_gb_mo,
        "server": size_server(burst_rps, structured_gb_yr1, media_gb_yr1),
        "db_connections": {"expected": db_conns_expected, "burst": db_conns_burst},
        "first_bottleneck_10x": bottleneck,
        "top_cost_sensitivity_drivers": sensitivity,
        "unit_economics": economics,
    }


def format_markdown(res: dict[str, Any]) -> str:
    lines = [
        f"## Capacity & Unit-Economics Estimate ({res['tier']['label']})",
        f"- **Provenance:** {res['provenance']['status']} | Date: `{res['provenance']['generated_date']}` | Region: `{res['provenance']['region']}`",
        f"- **Traffic Profile:** MAU `{res['inputs']['mau']:,}` | DAU `{res['inputs']['dau']:,}` | Read:Write `{res['inputs']['read_write_ratio']}`",
        "",
        "| Metric | Low | Expected (Peak) | Burst |",
        "|---|---|---|---|",
        f"| Requests / sec (RPS) | {res['traffic_rps']['low']} | {res['traffic_rps']['expected_peak']} | {res['traffic_rps']['burst']} |",
        f"| DB Connection Pool | — | {res['db_connections']['expected']} | {res['db_connections']['burst']} |",
        f"| Structured DB Storage | — | Yr 1: {res['storage_gb']['structured_yr1']} GB | Yr 3: {res['storage_gb']['structured_yr3']} GB |",
        f"| Object/Media Storage | — | Yr 1: {res['storage_gb']['media_yr1']} GB | Yr 3: {res['storage_gb']['media_yr3']} GB |",
        f"| Monthly Egress (est.) | — | {res['egress_gb_per_month']} GB/mo | {round(res['egress_gb_per_month'] * 2.5, 2)} GB/mo |",
        "",
        *server_lines(res["server"]),
        "",
        f"**First Predicted Bottleneck (10x):** {res['first_bottleneck_10x']}",
        "",
        "### Unit Economics Range (Infra + AI)",
        "| Scale | MAU | Low ($/mo) | Expected ($/mo) | High ($/mo) | Est. $/1K MAU |",
        "|---|---|---|---|---|---|",
    ]
    for row in res["unit_economics"]:
        lines.append(
            f"| {row['scale']} | {row['mau']:,} | ${row['monthly_usd_low']:,.2f} | "
            f"${row['monthly_usd_expected']:,.2f} | ${row['monthly_usd_high']:,.2f} | ${row['cost_per_1k_mau_usd']:,.2f} |"
        )
    lines.append("")
    lines.append("### Top Cost-Sensitivity Drivers")
    for idx, drv in enumerate(res["top_cost_sensitivity_drivers"], 1):
        lines.append(f"{idx}. {drv}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Estimate capacity ranges, tier, bottleneck, and 1x/10x/100x unit economics."
    )
    kind = parser.add_mutually_exclusive_group(required=True)
    kind.add_argument("--mau", type=int, help="online service: monthly active users")
    kind.add_argument("--visitors", type=int, help="event or site: total people over the whole event")
    event = parser.add_argument_group("event or site (with --visitors)")
    event.add_argument("--days", type=float, default=1, help="how many days it runs (default: 1)")
    event.add_argument("--hours", type=float, default=8, help="open hours per day (default: 8)")
    event.add_argument("--station", action="append", default=[], metavar="NAME:MINUTES:DESKS", help="a desk people queue for; repeat for each kind")
    event.add_argument("--requests-per-visitor", type=float, default=30.0, help="screens and saves per visitor, staff included (default: 30)")
    event.add_argument("--staff-devices", type=int, default=0, help="staff screens and displays open at once")
    event.add_argument("--record-kb", type=float, default=40.0, help="saved data per visitor in KB (default: 40)")
    event.add_argument("--files-mb", type=float, default=0.0, help="photos or files per visitor in MB")
    event.add_argument("--busiest-hour", type=float, default=2.0, help="busiest hour compared with the average (default: 2)")
    event.add_argument("--messages-per-visitor", type=float, default=0.0, help="SMS or WhatsApp messages per visitor")
    event.add_argument("--price-per-message", type=float, default=0.0, help="from a real quote")
    event.add_argument("--currency", default="USD", help="currency of --price-per-message")
    parser.add_argument("--dau-ratio", type=float, default=0.25, help="DAU/MAU ratio (default: 0.25)")
    parser.add_argument("--req-per-dau", type=float, default=40.0, help="Requests per DAU per day (default: 40)")
    parser.add_argument("--read-ratio", type=float, default=0.85, help="Read ratio 0..1 (default: 0.85)")
    parser.add_argument("--avg-payload-kb", type=float, default=12.0, help="Uncompressed avg API payload KB (default: 12)")
    parser.add_argument("--media-mb-per-dau", type=float, default=2.0, help="New media MB uploaded per DAU/month (default: 2)")
    parser.add_argument("--record-kb-per-write", type=float, default=2.0, help="Avg structured DB KB per write (default: 2)")
    parser.add_argument("--burst-multiplier", type=float, default=6.0, help="Burst multiplier over peak (default: 6)")
    parser.add_argument("--ai-calls-per-dau", type=float, default=0.0, help="LLM calls per DAU per day (default: 0)")
    parser.add_argument("--ai-cost-per-1k-calls", type=float, default=3.0, help="Est. USD per 1,000 LLM calls (default: 3.0)")
    parser.add_argument("--team-size", type=int, default=2, help="Engineering team size (default: 2)")
    parser.add_argument("--regulated", action="store_true", help="a formal audit or contract applies (HIPAA, PCI, SOC2): Tier 3")
    parser.add_argument("--sensitive-data", action="store_true", help="health, money, children or ID data: at least Tier 2")
    parser.add_argument("--region", type=str, default="us-east / eu-central (est.)", help="Primary deployment region")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args(argv)

    try:
        if args.visitors is not None:
            event_res = estimate_event(
                visitors=args.visitors,
                days=args.days,
                hours_per_day=args.hours,
                stations=[parse_station(v) for v in args.station],
                requests_per_visitor=args.requests_per_visitor,
                staff_devices=args.staff_devices,
                record_kb_per_visitor=args.record_kb,
                files_mb_per_visitor=args.files_mb,
                busiest_hour=args.busiest_hour,
                messages_per_visitor=args.messages_per_visitor,
                price_per_message=args.price_per_message,
                currency=args.currency,
                team_size=args.team_size,
                sensitive_data=args.sensitive_data,
                regulated=args.regulated,
            )
            print(json.dumps(event_res, indent=2) if args.json else format_event(event_res))
            return 0
        res = estimate_capacity(
            mau=args.mau,
            dau_ratio=args.dau_ratio,
            req_per_dau=args.req_per_dau,
            read_ratio=args.read_ratio,
            avg_payload_kb=args.avg_payload_kb,
            media_mb_per_dau_month=args.media_mb_per_dau,
            record_kb_per_write=args.record_kb_per_write,
            burst_multiplier=args.burst_multiplier,
            ai_calls_per_dau=args.ai_calls_per_dau,
            ai_cost_per_1k_calls=args.ai_cost_per_1k_calls,
            team_size=args.team_size,
            regulated=args.regulated,
            region=args.region,
            sensitive_data=args.sensitive_data,
        )
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(format_markdown(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
