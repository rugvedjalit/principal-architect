#!/usr/bin/env python3
"""
Knowledge-base refresher for maintainers (zero dependencies, needs internet).
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

kb/sources.json  written by people: official site, repository, support-date id,
                 pricing page and any price somebody read there (with the date).
kb/facts.json    written by this script: licence, newest release, archived or
                 not, supported versions with end dates, and broken links.

  refresh_kb.py            fetch everything and rewrite kb/facts.json
  refresh_kb.py --check    only check that every table row has a source (offline)

Set GITHUB_TOKEN to avoid GitHub's limit of 60 requests per hour. Nothing about
the user or a project is ever sent.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import lookup_kb

KB = Path(__file__).resolve().parent.parent / "kb"
AGENT = "Mozilla/5.0 (compatible; kb-refresh/1.0)"
TRIAL = re.compile(r"alpha|beta|canary|preview|nightly|[-.]?rc[-.\d]|[-.]pre\b", re.IGNORECASE)
COPYLEFT = re.compile(r"AGPL|SSPL|BUSL|BSL|GPL|Elastic|RSAL|FSL|Sustainable", re.IGNORECASE)


def fetch(url: str, token: str | None = None, method: str = "GET") -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "*/*"}, method=method)
    if token and url.startswith("https://api.github.com/"):
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=12) as response:
                return response.status, response.read(3_000_000)
        except urllib.error.HTTPError as exc:
            return exc.code, b""
        except (OSError, ValueError):
            if attempt:
                return 0, b""
    return 0, b""


def get_json(url: str, token: str | None = None) -> Any:
    status, body = fetch(url, token)
    try:
        return json.loads(body) if status == 200 else None
    except ValueError:
        return None


def support(slug: str, today: datetime.date) -> list[dict[str, Any]]:
    cycles = get_json(f"https://endoflife.date/api/{slug}.json") or []
    kept = []
    for c in cycles:
        end = c.get("eol")
        over = end is True or (isinstance(end, str) and end <= today.isoformat())
        kept.append({"cycle": str(c.get("cycle")), "latest": c.get("latest"), "lts": bool(c.get("lts")), "eol": end, "supported": not over})
    return kept


def newest_release(repo: str, tag: str | bool | None, token: str | None) -> dict[str, Any] | None:
    """The newest finished release. 'release_tag' in sources.json is a pattern for repositories that
    release many packages, or false where GitHub releases do not show the real version."""
    if tag is False:
        return None
    base = f"https://api.github.com/repos/{repo}/releases"
    fits = lambda r: not r.get("prerelease") and not TRIAL.search(text := str(r.get("tag_name"))) and (not tag or re.search(str(tag), text))
    latest = get_json(f"{base}/latest", token)
    if latest and fits(latest):
        return latest
    return next((r for r in get_json(f"{base}?per_page=100", token) or [] if fits(r)), None) if latest else None


def refresh_one(source: dict[str, Any], token: str | None, today: datetime.date) -> dict[str, Any]:
    fact = {k: source.get(k) for k in ("row", "product", "kb_file", "site", "repo", "pricing_url", "price_text", "price_checked_on")}
    if source.get("stopped"):
        fact["stopped"] = source["stopped"]
    fact["eol_slug"] = source.get("eol")
    problems = []
    if source.get("repo"):
        repo = get_json(f"https://api.github.com/repos/{source['repo']}", token)
        if repo:
            fact["repo"] = repo.get("full_name")
            fact["licence"] = (repo.get("license") or {}).get("spdx_id")
            fact["archived"] = bool(repo.get("archived"))
            fact["last_commit"] = (repo.get("pushed_at") or "")[:10]
            release = newest_release(fact["repo"], source.get("release_tag"), token)
            if source.get("licence"):  # read by a person, where GitHub shows only a part of the truth
                fact["licence"] = source["licence"]
            if release:
                fact["latest_release"], fact["released_on"] = release.get("tag_name"), (release.get("published_at") or "")[:10]
            if fact["archived"] and not source.get("stopped"):
                problems.append("repository is archived: the project has stopped or moved")
        else:
            problems.append(f"repository {source['repo']} not reachable")
    if source.get("eol"):
        fact["cycles"] = support(source["eol"], today)
        if not fact["cycles"]:
            problems.append(f"no support dates for '{source['eol']}'")
    for key in ("site", "pricing_url"):
        if source.get(key):
            status, _ = fetch(source[key])
            if status in (404, 410) or status == 0:
                problems.append(f"{key} does not open ({status or 'no answer'}): {source[key]}")
            elif status >= 400:
                fact.setdefault("not_checked", []).append(f"{key} refused an automatic check ({status})")
    if problems:
        fact["problems"] = problems
    return fact


def coverage() -> list[str]:
    sources = json.loads((KB / "sources.json").read_text(encoding="utf-8"))
    have = {(s["kb_file"], s["row"]) for s in sources}
    missing, rows = [], set()
    for path in sorted(KB.glob("*.md")):
        guide = lookup_kb.load_guide(path.name, KB)
        names = {row["name"] for row in lookup_kb.parse_kb_file(path)}
        missing += [f"{path.name}: '{n}' has no row in guide/{path.name} (where, when, why)" for n in sorted(names - set(guide))]
        missing += [f"guide/{path.name}: '{n}' is in no table" for n in sorted(set(guide) - names)]
        for row in lookup_kb.parse_kb_file(path):
            rows.add((path.name, row["name"]))
            if (path.name, row["name"]) not in have:
                missing.append(f"{path.name}: '{row['name']}' has no entry in sources.json")
    names = {name for _, name in rows}
    missing += [f"retired.json: '{old['name']}' still stands in a table" for old in json.loads((KB / "retired.json").read_text(encoding="utf-8")) if old["name"] in names]
    missing += [f"sources.json: '{row}' is in no table of {name}" for name, row in sorted(have - rows)]
    return missing


def licence_conflicts(facts: list[dict[str, Any]]) -> list[str]:
    tables = {(p.name, r["name"]): r["license_and_gotcha"] for p in KB.glob("*.md") for r in lookup_kb.parse_kb_file(p)}
    return [
        f"{f['kb_file']}: {f['product']} is {f['licence']} on GitHub but the table does not warn about it"
        for f in facts
        if f.get("licence") and COPYLEFT.search(f["licence"]) and not COPYLEFT.search(tables.get((f["kb_file"], f["row"]), ""))
    ]


RULE_FILES = [*sorted((KB.parent / "industries").glob("*.md")), KB.parent / "references" / "common-rules.md"]


def old_rules(today: datetime.date) -> list[str]:
    """Laws change: each rules table carries the date somebody last checked it."""
    found = []
    for path in RULE_FILES:
        date = re.search(r"[Cc]hecked:? (\d{4}-\d\d-\d\d)", path.read_text(encoding="utf-8"))
        if lookup_kb.is_stale(date.group(1) if date else None):
            found.append(f"{path.name}: rules last checked {date.group(1) if date else 'never'}. Read the official pages again")
    return found


def broken_rule_links() -> list[str]:
    links = sorted({(u, p.name) for p in RULE_FILES for u in re.findall(r"\]\((https?://[^)\s]+)", p.read_text(encoding="utf-8"))})
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        codes = list(pool.map(lambda link: fetch(link[0])[0], links))
    return [f"{name}: does not open ({code or 'no answer'}): {url}" for (url, name), code in zip(links, codes) if code in (0, 404, 410)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Refresh licence, version and support facts.")
    parser.add_argument("--check", action="store_true", help="offline: every table row must have a source and a guide row")
    args = parser.parse_args(argv)
    missing = coverage()
    for line in missing:
        print(f"MISSING  {line}")
    for line in old_rules(datetime.date.today()):
        print(f"OLD      {line}")
    if args.check:
        print("OK: every row has a source and a guide row" if not missing else f"{len(missing)} problems")
        return 1 if missing else 0

    sources = json.loads((KB / "sources.json").read_text(encoding="utf-8"))
    today, token = datetime.date.today(), os.environ.get("GITHUB_TOKEN")
    with concurrent.futures.ThreadPoolExecutor(max_workers=32) as pool:
        facts = list(pool.map(lambda s: refresh_one(s, token, today), sources))
    (KB / "facts.json").write_text(json.dumps({"made_by": "scripts/refresh_kb.py", "generated": today.isoformat(), "products": facts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for f in facts:
        for problem in f.get("problems", []):
            print(f"PROBLEM  {f['product']}: {problem}")
    for line in broken_rule_links():
        print(f"RULE     {line}")
    for line in licence_conflicts(facts):
        print(f"LICENCE  {line}")
    print(f"Saved facts for {len(facts)} products.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
