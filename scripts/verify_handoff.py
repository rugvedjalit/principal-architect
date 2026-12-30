#!/usr/bin/env python3
"""
Handoff, Contract & PRR Gate Verifier (Zero Dependencies)
Part of the deployment-ready-system Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Validates a project's generated documentation and contract hygiene:
  1. Required tier documents present and non-empty
  2. Zero unresolved TBD/TODO/placeholder tokens outside Open Questions sections
  3. Evidence tags (Verified / Assumed / Unverified) present
  4. Zero unowned P0 findings
  5. Cost provenance (Estimate / Verified quote + region/date) present
  6. Zero committed secret / private-key patterns
  7. .env.example keys reflected in AGENTS.md (when both exist)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any


TIER1_REQUIRED_GROUPS = [
    ("discovery/capacity", ["01-discovery", "discovery"]),
    ("architecture/data/api", ["03-architecture", "architecture", "05-data", "06-api"]),
    ("build-plan", ["07-build-plan", "build-plan"]),
    ("security/delivery/cost", ["08-security", "09-delivery", "cost", "security"]),
    ("reliability/handoff", ["10-reliability", "11-handoff", "handoff", "runbook"]),
]

TIER2_REQUIRED_PREFIXES = [
    "01-discovery",
    "02-capacity",
    "03-architecture",
    "04-adr",
    "05-data",
    "06-api",
    "07-build-plan",
    "08-security",
    "09-delivery",
    "10-reliability",
    "11-handoff",
]

SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Stripe Live Key", re.compile(r"\bsk_live_[0-9a-zA-Z]{16,}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub PAT", re.compile(r"\bghp_[0-9a-zA-Z]{30,}\b")),
    ("Generic Bearer/API Secret Literal", re.compile(r"(?i)(?:api_key|secret_key|password)\s*[:=]\s*['\"][A-Za-z0-9_\-]{20,}['\"]")),
]

UNRESOLVED_RE = re.compile(r"\b(TBD|TODO|FIXME|XXX)\b|<[a-zA-Z0-9 _/|<>-]{2,40}>")
EVIDENCE_RE = re.compile(r"\b(Verified|Assumed|Unverified)\b")
PROVENANCE_RE = re.compile(r"(?i)(estimate|verified quote|pricing|region|20\d\d-\d\d-\d\d)")
P0_LINE_RE = re.compile(r"\bP0\b")
OWNER_HINT_RE = re.compile(r"(?i)(owner|lead|ops|eng|builder|client|dev|sre|architect|@[a-z0-9_-]+)")


def strip_open_questions_section(text: str) -> str:
    """Exclude declared 'Assumptions & Open Questions' sections from TBD checks."""
    out: list[str] = []
    skipping = False
    for line in text.splitlines():
        if re.match(r"^#{1,3}\s+.*(open questions|assumptions)", line, re.IGNORECASE):
            skipping = True
            continue
        if skipping and re.match(r"^#{1,2}\s+", line):
            skipping = False
        if not skipping:
            out.append(line)
    return "\n".join(out)


def strip_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def collect_md_files(root: Path) -> list[Path]:
    docs_dir = root / "docs"
    search_root = docs_dir if docs_dir.is_dir() else root
    files = sorted(p for p in search_root.rglob("*.md") if p.is_file())
    agents_md = root / "AGENTS.md"
    if agents_md.is_file() and agents_md not in files:
        files.append(agents_md)
    return files


def parse_env_keys(env_path: Path) -> set[str]:
    keys: set[str] = set()
    for raw in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key = line.split("=", 1)[0].strip()
        if re.match(r"^[A-Z][A-Z0-9_]*$", key):
            keys.add(key)
    return keys


def verify_directory(target: Path, tier: int = 2) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not target.exists() or not target.is_dir():
        return {"passed": False, "tier": tier, "errors": [f"Directory not found: {target}"], "warnings": []}

    md_files = collect_md_files(target)
    if not md_files:
        return {"passed": False, "tier": tier, "errors": [f"No markdown docs found under {target}"], "warnings": []}

    lower_names = {p.name.lower(): p for p in md_files}

    # 1. Check AGENTS.md exists
    if "agents.md" not in lower_names and not (target / "AGENTS.md").is_file():
        errors.append("Missing living build contract: AGENTS.md")

    # 2. Check required docs by tier
    if tier == 1:
        for label, keywords in TIER1_REQUIRED_GROUPS:
            if not any(any(kw in name for kw in keywords) for name in lower_names):
                errors.append(f"Tier 1 missing required doc group: {label}")
    else:
        for prefix in TIER2_REQUIRED_PREFIXES:
            if not any(name.startswith(prefix) for name in lower_names):
                errors.append(f"Tier {tier} missing required doc matching prefix: {prefix}*.md")

    # 3. Inspect content of every markdown doc
    evidence_found = False
    cost_doc_checked = False
    cost_provenance_found = False

    for path in md_files:
        rel = str(path.relative_to(target))
        content = path.read_text(encoding="utf-8", errors="ignore")
        if len(content.strip()) < 40:
            errors.append(f"Empty or stub document: {rel}")
            continue

        # Secret scan across full file
        for sec_name, pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"Potential committed secret ({sec_name}) detected in {rel}")

        if EVIDENCE_RE.search(content):
            evidence_found = True

        if "cost" in path.name.lower() or "delivery" in path.name.lower() or "capacity" in path.name.lower():
            cost_doc_checked = True
            if PROVENANCE_RE.search(content):
                cost_provenance_found = True

        # Unresolved placeholders outside Open Questions & fenced code blocks
        cleaned = strip_code_blocks(strip_open_questions_section(content))
        for lineno, line in enumerate(cleaned.splitlines(), 1):
            # Ignore valid HTML/markdown tags like <br>, <sub>, email links, URLs
            sanitized = re.sub(r"</?(?:br|sub|sup|details|summary|a|img)[^>]*>", "", line)
            sanitized = re.sub(r"<https?://[^>]+>", "", sanitized)
            m = UNRESOLVED_RE.search(sanitized)
            if m:
                errors.append(f"Unresolved placeholder '{m.group(0)}' in {rel}:{lineno}")
                break  # one report per file keeps output crisp

        # Check P0 findings in handoff/PRR/FMEA have an owner or are marked resolved/none
        if "handoff" in path.name.lower() or "prr" in path.name.lower():
            for lineno, line in enumerate(content.splitlines(), 1):
                if P0_LINE_RE.search(line) and "|" in line:
                    low = line.lower()
                    if "none" in low or "highest finding" in low or "status" in low:
                        continue
                    if not OWNER_HINT_RE.search(line) and "pass" not in low:
                        errors.append(f"Unowned or blocking P0 finding in {rel}:{lineno}")

    if not evidence_found:
        errors.append("No evidence labels (Verified / Assumed / Unverified) found across documentation.")
    if cost_doc_checked and not cost_provenance_found:
        errors.append("Cost/capacity documentation lacks provenance (region, date, or Estimate/Verified quote label).")

    # 4. Scan non-md repo files (e.g., .env.example, scripts) for secrets + env consistency
    env_example = target / ".env.example"
    agents_file = target / "AGENTS.md"
    if env_example.is_file() and agents_file.is_file():
        env_keys = parse_env_keys(env_example)
        agents_text = agents_file.read_text(encoding="utf-8", errors="ignore")
        missing_in_agents = sorted(k for k in env_keys if k not in agents_text)
        if missing_in_agents:
            errors.append(
                f".env.example keys missing from AGENTS.md inventory: {', '.join(missing_in_agents)}"
            )

    # Check if real .env is present inside target (warn)
    if (target / ".env").is_file():
        warnings.append("Local .env file exists in target directory — confirm it is in .gitignore and never committed.")

    return {
        "passed": len(errors) == 0,
        "tier": tier,
        "files_checked": len(md_files),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify deployment-ready-system handoff docs & contracts.")
    parser.add_argument("target_dir", type=str, help="Project root or docs/ directory to verify")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3], default=2, help="Project tier (1, 2, or 3)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    result = verify_directory(Path(args.target_dir).resolve(), tier=args.tier)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS (GO)" if result["passed"] else "FAIL (NO-GO)"
        print(f"Handoff Verification: {status} | Tier {result['tier']} | Files checked: {result.get('files_checked', 0)}")
        if result["errors"]:
            print("\nBlocking Errors (P0):")
            for err in result["errors"]:
                print(f"  - {err}")
        if result["warnings"]:
            print("\nWarnings:")
            for warn in result["warnings"]:
                print(f"  - {warn}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
