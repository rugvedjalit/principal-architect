#!/usr/bin/env python3
"""
Capacity, Egress, Tier & Unit-Economics Range Estimator (Zero Dependencies)
Part of the deployment-ready-system Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Turns plain-English usage inputs into Low / Expected / Burst capacity ranges,
storage growth, egress, DB connection budgets, first predicted bottleneck,
and 1x / 10x / 100x monthly cost ranges with explicit provenance.
"""

from __future__ import annotations

import argparse
import datetime
import json
import math
import sys
from typing import Any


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
    elif dau >= 10_000 or team_size >= 4 or burst_rps >= 250:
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
            "status": "Assumed (Estimate — validate provider quotes & load test before launch)",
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
    parser.add_argument("--mau", type=int, required=True, help="Monthly Active Users (launch/expected)")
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
    parser.add_argument("--regulated", action="store_true", help="Strict regulatory vertical (HIPAA/PCI/SOC2)")
    parser.add_argument("--region", type=str, default="us-east / eu-central (est.)", help="Primary deployment region")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args(argv)

    try:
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
