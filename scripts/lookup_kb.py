#!/usr/bin/env python3
"""
Local Tech R&D Knowledge Base Lookup CLI (Zero Web-Search Tokens, Zero Dependencies)
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Queries local Markdown tables in kb/*.md so agents get open-source, managed and
paid options without internet searches. Adds facts that refresh_kb.py fetched
from official sources (licence, supported version, end of support, price, link).
Warns when the facts are older than 180 days, or a price older than 90.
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
    **dict.fromkeys(("frameworks", "backend", "api"), ("languages-frameworks.md", "server-frameworks.md")),
    "languages": "languages-frameworks.md",
    "frontend": "languages-frameworks.md",
    "ui": "languages-frameworks.md",
    "cms": "languages-frameworks.md",
    "mobile": "languages-frameworks.md",
    "admin": "languages-frameworks.md",
    "ownserver": "own-server-virtualization.md",
    "vm": "own-server-virtualization.md",
    "backup": "own-server-virtualization.md",
    "messaging": "sms-whatsapp-push.md",
    "sms": "sms-whatsapp-push.md",
    "whatsapp": "sms-whatsapp-push.md",
    "push": "sms-whatsapp-push.md",
    **dict.fromkeys(("files", "images", "pdf", "documents", "video", "ocr", "3d"), "files-images-documents.md"),
    **dict.fromkeys(("maps", "gis", "location", "routes"), "maps-gis-location.md"),
    **dict.fromkeys(("protocols", "iot", "edi", "fhir"), "industry-protocols.md"),
    **dict.fromkeys(("readymade", "products", "erp"), "ready-made-products.md"),
}

# The longer tables behind the first choices. They are read second, so first choices stay on top.
MORE = {
    "web-ui-tools.md": "frontend ui components charts css bundler",
    "data-access-tools.md": "orm dataaccess migrations",
    "testing-quality-tools.md": "testing tests quality loadtest scanners",
    "data-ai-tools.md": "ai llm aiapps agents ml dataengineering analytics bi",
    "databases-more.md": "databases database db storage",
    "platform-more.md": "hosting compute cicd iac cloud kubernetes baas git",
    "security-payments-monitoring-more.md": "security auth payments observability monitoring flags webanalytics cms automation",
    "messaging-more.md": "comms queues queue streaming email realtime workflows",
    "mobile-desktop-games-devices.md": "mobile desktop games devices blockchain",
    "networking-more.md": "network lb vpn dns gateway",
    "languages-more.md": "languages",
}
for _file, _domains in MORE.items():
    for _domain in _domains.split():
        _first = DOMAIN_MAP.get(_domain, ())
        DOMAIN_MAP[_domain] = (*((_first,) if isinstance(_first, str) else _first), _file)

# A file can hold several subjects: rows of the asked subject come first.
SUBJECT = {
    "auth": "Auth|Login", "payments": "Payment", "observability": "Observability|Watch", "monitoring": "Observability|Watch",
    "flags": "Learn How", "webanalytics": "Learn How", "analytics": "Reports", "bi": "Reports", "cms": "Content Systems|Admin", "automation": "Without Much Code",
    "ai": "AI|Machine", "llm": "AI", "aiapps": "AI", "agents": "AI", "ml": "Machine", "dataengineering": "Move and|Very Much Data",
    "email": "Email", "realtime": "Real-Time|Live", "queue": "Queue|Jobs|Brokers", "queues": "Queue|Jobs|Brokers", "streaming": "Streaming|Brokers", "workflows": "Workflow|Processes",
    "kubernetes": "Kubernetes", "cloud": "Cloud", "cicd": "CI/CD|Build Servers", "iac": "Infrastructure|Describe", "baas": "Ready Backends", "git": "Code Hosts",
    "components": "Components", "charts": "Charts", "css": "Styling", "bundler": "Build Tools", "loadtest": "Load Tests", "scanners": "Security Problems",
    "storage": "Storage", "mobile": "Mobile|Phone", "desktop": "Desktop", "games": "Games", "devices": "Small Devices", "blockchain": "Blockchain",
    "vpn": "Private Net", "dns": "Names", "gateway": "Gateway", "frontend": "Web Screens|Screen Libraries", "ui": "Web Screens|Screen Libraries|Ready Screen", "admin": "Admin", "migrations": "Database Changes",
}


def parse_kb_file(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8", errors="ignore")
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
    return rows


def load_guide(fname: str, kb_dir: Path = KB_DIR) -> dict[str, dict[str, str]]:
    """Where, when and why for each row of one table (kb/guide/<same name>)."""
    path = kb_dir / "guide" / fname
    guide: dict[str, dict[str, str]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines() if path.is_file() else ():
        parts = [c.strip() for c in raw.strip().strip("|").split("|")]
        if raw.startswith("| **") and len(parts) == 4:
            guide[parts[0].replace("**", "")] = dict(zip(("where", "when", "why"), parts[1:]))
    return guide


def retired(name: str, kb_dir: Path = KB_DIR) -> dict[str, str] | None:
    """An old tool that we took out of the tables, with what to use instead."""
    try:
        rows = json.loads((kb_dir / "retired.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None

    def plain(text: str) -> str:  # "Yii 2", "Sails.js", "Apache Cordova" and "sails", "cordova" are one name
        return re.sub(r"(\.?js|[\s\d.]+)$", "", re.sub(r" \(.*|^apache ", "", text.strip().lower()))

    if plain(name) == "spark" and "java" not in name.lower():  # Apache Spark is alive, only the small Java framework is old
        return None
    return next((r for r in rows if plain(name) in {plain(n) for n in (r["name"], *r["name"].split(" / "))}), None)


def is_stale(checked_on: str | None, max_age_days: int = 180) -> bool:
    if not checked_on:
        return True
    try:
        dt = datetime.date.fromisoformat(checked_on)
    except ValueError:
        return True
    return (datetime.date.today() - dt).days > max_age_days


def load_facts(kb_dir: Path = KB_DIR) -> tuple[str | None, dict[tuple[str, str], list[dict[str, Any]]]]:
    try:
        raw = json.loads((kb_dir / "facts.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None, {}
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for fact in raw.get("products", []):
        grouped.setdefault((fact["kb_file"], fact["row"]), []).append(fact)
    return raw.get("generated"), grouped


def describe_fact(fact: dict[str, Any], today: datetime.date | None = None) -> str:
    """One short line of facts for one product."""
    now = (today or datetime.date.today()).isoformat()
    bits = []
    live = [c for c in fact.get("cycles") or [] if c.get("eol") is False or (isinstance(c.get("eol"), str) and c["eol"] > now)]
    lts = [c for c in live if c.get("lts")]
    if live:
        shown = (lts or live)[:3]
        bits.append("supported: " + ", ".join(f"{c['cycle']}" + (f" (until {c['eol']})" if c.get("eol") else "") for c in shown))
    elif fact.get("cycles"):
        bits.append("NO SUPPORTED VERSION")
    elif fact.get("latest_release"):
        bits.append(f"newest {fact['latest_release']} ({fact.get('released_on')})")
    if fact.get("licence") and fact["licence"] != "NOASSERTION":
        bits.append(fact["licence"])
    if fact.get("stopped"):
        bits.append(f"DO NOT START WITH IT: {fact['stopped']}")
    elif fact.get("archived"):
        bits.append("PROJECT ARCHIVED")
    elif fact.get("last_commit") and is_stale(fact["last_commit"], 540):
        bits.append(f"QUIET: no change since {fact['last_commit']}")
    if fact.get("price_text"):
        old = is_stale(fact.get("price_checked_on"), 90)
        bits.append(f"price {fact['price_text']} (read {fact.get('price_checked_on')}{', OLD: check the page again' if old else ''})")
    elif fact.get("pricing_url"):
        bits.append(f"price: see {fact['pricing_url']}")
    link = fact.get("site") or ""
    return f"{fact['product']}: " + "; ".join(bits + ([link] if link else []))


def has_word(term: str, text: str) -> bool:
    """Very short words such as "go" or "ai" must stand alone, or they are found inside "good" and "email"."""
    if len(term) <= 2:
        return re.search(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", text) is not None
    term = term.replace("\u00b5", "u").replace("\u03bc", "u")  # the sign in "µWebSockets.js"
    return term in text or (len(term) > 4 and re.sub(r"(\.[jt]s|js)$", "", term) in text)  # "Koa.js" and "ElysiaJS" are in the table as Koa and Elysia


def is_over(row: dict[str, Any]) -> bool:
    """Our table says that this project has stopped, is ending or has been quiet for long."""
    return re.search(r"\b(STOPPED|ENDING|QUIET)\b", row["license_and_gotcha"]) is not None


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
        files = [kb_dir / f for f in ([fname] if isinstance(fname, str) else fname)]
    else:
        files = sorted(kb_dir.glob("*.md"), key=lambda p: (p.name in MORE or p.name == "server-frameworks.md", p.name))

    matches: list[dict[str, Any]] = []
    facts_date, facts = load_facts(kb_dir)

    q_terms = [t.lower() for t in (query or "").split() if t.strip()]
    tier_low = (tier or "").lower().strip()

    for fpath in files:
        if not fpath.is_file():
            continue
        guide = load_guide(fpath.name, kb_dir)
        for r in parse_kb_file(fpath):
            haystack = " ".join([r["section"], r["name"], r["type"], r["main_use"], r["model"], r["license_and_gotcha"]]).lower()
            if q_terms and not all(has_word(t, haystack) for t in q_terms):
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
                or any(k in r["license_and_gotcha"].lower() for k in ("agpl", "sspl", "bsl", "busl", "gpl", "fsl", "rsal", "elastic", "sustainable", "proprietary", "eol", "commercial"))
            ):
                continue
            matches.append({**r, **guide.get(r["name"], {}), "facts": [describe_fact(f) for f in facts.get((r["file"], r["name"]), [])]})

    if domain and q_terms and not matches:  # perhaps it stands under another subject
        return query_kb(None, query, tier, permissive_only, limit, kb_dir)
    subject = SUBJECT.get((domain or "").lower(), "")
    matches.sort(key=lambda r: (is_over(r), not re.search(subject, r["section"])))  # what nobody should start with comes last
    return {
        "facts_fetched": facts_date,
        "total_matches": len(matches),
        "returned": min(len(matches), limit),
        "stale": is_stale(facts_date),
        "results": matches[:limit],
        "retired": retired(query or "", kb_dir),
    }


def format_markdown(res: dict[str, Any], why: bool = False) -> str:
    lines = [f"### Local KB Results ({res['returned']} of {res['total_matches']} matches — 0 web-search tokens)"]
    if res["stale"]:
        lines.append(f"> **OLD: last checked {res['facts_fetched'] or 'never'}. Run `scripts/refresh_kb.py`, or check the official page before you decide.**")
    if res.get("retired"):
        old = res["retired"]
        lines.append(f"> **Do not start with {old['name']}** ({old.get('stopped') or 'old: a better choice exists'}). Use {old['use_instead']} instead.")
    if not res["results"] and not res.get("retired"):
        lines.append("_No local KB matches found. Broaden query or fall back to live web search._")
    if not res["results"]:
        return "\n".join(lines)
    lines.append("")
    lines.append("| Name | Type | Main Use | Open Source / Paid | License & Gotcha |")
    lines.append("|---|---|---|---|---|")
    for r in res["results"]:
        lines.append(
            f"| **{r['name']}** | {r['type']} | {r['main_use']} | {r['model']} | {r['license_and_gotcha']} |"
        )
    guided = [r for r in res["results"] if r.get("why")]
    if guided and (why or len(res["results"]) <= 5):  # a wide search stays short
        lines += ["", "Where, when and why:"]
        lines += [f"- **{r['name']}**: where: {r['where']}. When: {r['when']}. Why: {r['why']}." for r in guided]
    elif guided:
        lines += ["", "_Where, when and why for each: search by name, or add `--why`._"]
    known = [(r["name"], r["facts"]) for r in res["results"] if r["facts"]]
    if known:
        lines += ["", f"Checked facts (fetched {res['facts_fetched']} from official sources):"]
        lines += [f"- {line}" for _, entries in known for line in entries]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search local pre-researched tech KB (zero web-search tokens).")
    parser.add_argument("--domain", type=str, help="databases, orm, files, maps, caching, comms, protocols, messaging, network, hosting, ownserver, languages, frameworks, ui, mobile, testing, security, payments, observability, analytics, ai, cms, automation, readymade")
    parser.add_argument("--query", "-q", nargs="+", default=[], help="Space-separated keywords to match (e.g. 'vector', 'in-memory', 'postgres', 'cdn')")
    parser.add_argument("--tier", type=str, choices=["oss", "paid", "free"], help="Filter by Open Source / Paid / Free")
    parser.add_argument("--permissive-only", action="store_true", help="Exclude AGPL/SSPL/BSL/GPL/Proprietary/EOL entries")
    parser.add_argument("--limit", type=int, default=15, help="Max rows to print (default: 15)")
    parser.add_argument("--why", action="store_true", help="Also show where, when and why for every row (always shown for 5 rows or fewer)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    try:
        res = query_kb(
            domain=args.domain,
            query=" ".join(args.query),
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
        print(format_markdown(res, args.why))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
