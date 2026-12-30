#!/usr/bin/env python3
"""
Local Tech R&D Knowledge Base Lookup CLI (Zero Web-Search Tokens, Zero Dependencies)
Part of the deployment-ready-system Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Queries pre-researched local Markdown tables in kb/*.md so AI agents get
verified Open-Source, Managed-OSS, and Paid options in ~150 tokens without
burning tokens on internet searches. Automatically warns if verified_date > 180d.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any


KB_DIR = Path(__file__).resolve().parent.parent / "kb"

DOMAIN_MAP = {
    "caching": "caching-and-cdn.md",
    "cache": "caching-and-cdn.md",
    "cdn": "caching-and-cdn.md",
    "databases": "databases.md",
    "database": "databases.md",
    "db": "databases.md",
    "storage": "databases.md",
    "comms": "queues-streaming-comms.md",
    "queues": "queues-streaming-comms.md",
    "queue": "queues-streaming-comms.md",
    "streaming": "queues-streaming-comms.md",
    "email": "queues-streaming-comms.md",
    "network": "load-balancers-networking.md",
    "lb": "load-balancers-networking.md",
    "hosting": "hosting-compute-cicd.md",
    "compute": "hosting-compute-cicd.md",
    "cicd": "hosting-compute-cicd.md",
    "iac": "hosting-compute-cicd.md",
    "security": "security-auth-payments-obs-ai.md",
    "auth": "security-auth-payments-obs-ai.md",
    "payments": "security-auth-payments-obs-ai.md",
    "observability": "security-auth-payments-obs-ai.md",
    "ai": "security-auth-payments-obs-ai.md",
    "llm": "security-auth-payments-obs-ai.md",
}

VERIFIED_RE = re.compile(r"Verified:\s*`?(20\d\d-\d\d-\d\d)`?")


def parse_kb_file(path: Path) -> tuple[str | None, list[dict[str, str]]]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = VERIFIED_RE.search(text)
    verified_date = m.group(1) if m else None
    section = path.stem
    rows: list[dict[str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if not line.startswith("|") or not line.endswith("|"):
            continue
        parts = [c.strip() for c in line.strip("|").split("|")]
        if len(parts) < 5:
            continue
        if parts[0].lower() == "name" or set(parts[0]) <= {"-", ":"}:
            continue
        rows.append(
            {
                "file": path.name,
                "section": section,
                "name": parts[0].replace("**", "").replace("*", ""),
                "type": parts[1],
                "main_use": parts[2],
                "model": parts[3],
                "license_and_gotcha": parts[4],
            }
        )
    return verified_date, rows


def is_stale(verified_date: str | None, max_age_days: int = 180) -> bool:
    if not verified_date:
        return True
    try:
        dt = datetime.date.fromisoformat(verified_date)
    except ValueError:
        return True
    return (datetime.date.today() - dt).days > max_age_days


def query_kb(
    domain: str | None = None,
    query: str | None = None,
    tier: str | None = None,
    permissive_only: bool = False,
    limit: int = 15,
    kb_dir: Path = KB_DIR,
) -> dict[str, Any]:
    if domain:
        fname = DOMAIN_MAP.get(domain.lower())
        if not fname:
            raise ValueError(f"Unknown domain '{domain}'. Available: {', '.join(sorted(set(DOMAIN_MAP.keys())))}")
        files = [kb_dir / fname]
    else:
        files = sorted(kb_dir.glob("*.md"))

    matches: list[dict[str, str]] = []
    stale_files: list[str] = []
    verified_dates: dict[str, str | None] = {}

    q_terms = [t.lower() for t in (query or "").split() if t.strip()]
    tier_low = (tier or "").lower().strip()

    for fpath in files:
        if not fpath.is_file():
            continue
        vdate, rows = parse_kb_file(fpath)
        verified_dates[fpath.name] = vdate
        if is_stale(vdate):
            stale_files.append(f"{fpath.name} (verified {vdate or 'unknown'})")

        for r in rows:
            haystack = " ".join([r["section"], r["name"], r["type"], r["main_use"], r["model"], r["license_and_gotcha"]]).lower()
            if q_terms and not all(t in haystack for t in q_terms):
                continue
            model_low = r["model"].lower()
            if tier_low == "oss" and "open source" not in model_low:
                continue
            if tier_low == "paid" and not any(k in model_low for k in ("paid", "commercial")):
                continue
            if tier_low == "free" and not any(k in model_low for k in ("open source", "free")):
                continue
            if permissive_only and (
                "⚠️" in r["license_and_gotcha"]
                or "open source" not in model_low
                or any(k in r["license_and_gotcha"].lower() for k in ("agpl", "sspl", "bsl", "gpl", "proprietary", "eol", "commercial"))
            ):
                continue
            matches.append(r)

    return {
        "total_matches": len(matches),
        "returned": min(len(matches), limit),
        "stale_warnings": stale_files,
        "verified_dates": verified_dates,
        "results": matches[:limit],
    }


def format_markdown(res: dict[str, Any]) -> str:
    lines = [f"### Local KB Results ({res['returned']} of {res['total_matches']} matches — 0 web-search tokens)"]
    if res["stale_warnings"]:
        lines.append(f"> **[STALE >180d — re-verify before purchase]:** {', '.join(res['stale_warnings'])}")
    if not res["results"]:
        lines.append("_No local KB matches found. Broaden query or fall back to live web search._")
        return "\n".join(lines)
    lines.append("")
    lines.append("| Name | Type | Main Use | Open Source / Paid | License & Gotcha |")
    lines.append("|---|---|---|---|---|")
    for r in res["results"]:
        lines.append(
            f"| **{r['name']}** | {r['type']} | {r['main_use']} | {r['model']} | {r['license_and_gotcha']} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search local pre-researched tech KB (zero web-search tokens).")
    parser.add_argument("--domain", type=str, help="Domain filter (caching, databases, comms, network, hosting, security, ai, observability, etc.)")
    parser.add_argument("--query", "-q", type=str, help="Space-separated keywords to match (e.g. 'vector', 'in-memory', 'postgres', 'cdn')")
    parser.add_argument("--tier", type=str, choices=["oss", "paid", "free"], help="Filter by Open Source / Paid / Free")
    parser.add_argument("--permissive-only", action="store_true", help="Exclude AGPL/SSPL/BSL/GPL/Proprietary/EOL entries")
    parser.add_argument("--limit", type=int, default=15, help="Max rows to print (default: 15)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    try:
        res = query_kb(
            domain=args.domain,
            query=args.query,
            tier=args.tier,
            permissive_only=args.permissive_only,
            limit=args.limit,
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
