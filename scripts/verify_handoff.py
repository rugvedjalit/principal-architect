#!/usr/bin/env python3
"""
Handoff checker (zero dependencies).
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

  verify_handoff.py <project_dir> --phase plan     approvals + documents
  verify_handoff.py <project_dir> --phase launch   the same + code + recorded proofs

The verdict is worked out here, never typed by the agent:
  plan    READY TO BUILD | NOT READY
  launch  GO | CONDITIONAL GO (checks the user agreed to skip) | NO-GO

What it cannot do: judge whether a design is wise, or whether a test is a good
test, or stop somebody who forges the record on purpose. It catches missing approvals, empty or unrelated documents, documents
that disagree with the code, out-of-support versions, and claims nobody ran.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any

import architecture
import project as tracker
import prove
import render_pack

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_DIR / "templates"

# Small projects get three short files; bigger ones get one file per subject.
# Each entry: file prefix -> templates whose sections it must contain.
TIER1_DOCS = {
    "03-design": ["small-design.md"],
    "07-build-plan": ["07-build-plan.md"],
    "08-security-and-operations": ["small-security-and-operations.md"],
}
TIER2_DOCS = {name[:-3]: [name] for name in (
    "01-discovery-brief.md", "02-capacity-model.md", "03-architecture.md", "04-adr-and-ledger.md", "05-data-contract.md", "06-api-contract.md",
    "07-build-plan.md", "08-security-compliance.md", "09-delivery-and-cost.md", "10-reliability-dr-runbooks.md")}
HANDOFF = {"11-handoff-pack": ["11-handoff-pack.md"]}

SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Stripe live key", re.compile(r"\bsk_live_[0-9a-zA-Z]{16,}\b")),
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[0-9a-zA-Z]{30,}\b")),
    ("password or key written in the file", re.compile(r"(?i)(?:api_key|secret_key|password)\s*[:=]\s*['\"][A-Za-z0-9_\-]{20,}['\"]")),
]
PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|FIXME|XXX)\b|`<[^`\n]{2,120}>`|(?<![\w])<[a-zA-Z][a-zA-Z0-9 _/|,.-]{1,60}>")
HTML_TAG_RE = re.compile(r"</?(?:br|hr|sub|sup|details|summary|a|img|b|i|p|code|pre|kbd|span|div|script|style|input|button|form|label|select|option|table|tr|td|th|html|head|body|h[1-6]|ul|ol|li|strong|em|iframe|svg|video|audio)\b[^>]*>|<https?://[^>]+>|<[^>\s]+@[^>\s]+>")
FALLBACK_SECRET_RE = re.compile(r"\$\{[A-Z0-9_]*(?:PASSWORD|SECRET|TOKEN|PRIVATE_KEY)[A-Z0-9_]*:?-([^}]+)\}")
PREFILLED_PASSWORD_RE = re.compile(r"(?i)(?:pass(?:word|wd)?\w*[^\n'\"]{0,60}(?:useState|defaultValue|initialValue|ref)\s*[=(]\s*\(?\s*['\"][^'\"\s]{6,}['\"]|(?:demo|default)_?pass\w*\s*(?::\s*\w+\s*)?=\s*['\"][^'\"\s]{6,}['\"]|password\s*<code>\s*[^<{\s]{6,})")
HALF_BUILT_RE = re.compile(r"(?i)\b(?:TODO|FIXME|not implemented|stub(?:bed)?|placeholder|for demo(?: purposes)?|in a real (?:app|system|implementation)|in production (?:this|you|we) would|simulat(?:e|ed|es|ing))\b")
IMAGE_RE = re.compile(r"(?im)^\s*(?:FROM|image:)\s+(?:--platform=\S+\s+)?['\"]?(?:[\w.-]+/)*([a-z][\w.-]*):v?(\d+(?:\.\d+)*)")
CODE_SUFFIXES = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".go", ".rb", ".php", ".java", ".kt", ".cs", ".rs", ".dart", ".swift", ".html"}
WORDS_RE = re.compile(r"[A-Za-z][A-Za-z'-]{2,}")
# The only sections that may be left out with "Not needed here: ...".
OPTIONAL_RE = re.compile(r"webhook|economics|scaling|traffic|third party|outside services|api conventions|event schemas|protocols|feature flags|environment parity|overload|finops|it grows|detected signals|connection pooling|bounded modules")
IMAGE_SLUGS = {"node": "nodejs", "postgres": "postgresql", "golang": "go", "openjdk": "eclipse-temurin", "mongo": "mongodb", "aspnet": "dotnet", "sdk": "dotnet", "runtime": "dotnet"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def plain(value: str) -> str:
    return re.sub(r"[\W_]+", " ", value.lower()).strip()


def has_words(value: str) -> bool:
    """Enough text to say something, in any language."""
    return len(WORDS_RE.findall(value)) >= 6 or sum(ch.isalpha() and not ch.isascii() for ch in value) >= 12


def numbered(body: str) -> dict[str, str]:
    """Section number -> heading, to find translated headings."""
    return {m.group(1): plain(re.sub(r"\(.*?\)", "", m.group(2))) for m in re.finditer(r"(?m)^##\s+(\d+)[.)]?\s+(.*)$", body)}


def sections(body: str) -> dict[str, str]:
    """Level-2 headings -> text below them (numbers and bracketed notes removed)."""
    found: dict[str, list[str]] = {}
    current, fenced = None, False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        match = None if fenced else re.match(r"^##\s+(.*)", line)
        if match:
            current = plain(re.sub(r"\(.*?\)", "", re.sub(r"^\d+[.)]?\s*", "", match.group(1))))
            found.setdefault(current, [])
        elif current is not None:
            found[current].append(line)
    return {k: "\n".join(v) for k, v in found.items()}


def same_heading(wanted: str, present: str) -> bool:
    a, b = {w for w in wanted.split() if len(w) > 2}, {w for w in present.split() if len(w) > 2}
    return bool(a) and len(a & b) / len(a) >= 0.5


def document_errors(root: Path, data: dict[str, Any], phase: str) -> list[str]:
    docs = root / "docs"
    tier = tracker.number((data.get("project") or {}).get("tier"), 1)
    language = tracker.text((data.get("project") or {}).get("language")).lower() or "english"
    wanted = dict(TIER1_DOCS if tier == 1 else TIER2_DOCS)
    if phase == "launch":
        wanted.update(HANDOFF)
    present = {p.name.lower(): p for p in docs.glob("*.md")}
    errors, combined = [], ""
    for prefix, sources in wanted.items():
        path = next((p for name, p in sorted(present.items()) if name.startswith(prefix)), None)
        if not path:
            errors.append(f"docs/{prefix}*.md is missing (template: {', '.join(sources)})")
            continue
        body = read(path)
        numbers = numbered(body)
        combined += "\n" + body
        have = sections(body)
        skipped = [plain(x) for line in re.findall(r"(?im)^\W*not needed here\W*(.+)$", body) for x in re.split(r"[;,(]", line)]
        for source in sources:
            template = read(TEMPLATES / source)
            order = {h: n for n, h in numbered(template).items()}
            for heading in sections(template):
                match = next((h for h in have if same_heading(heading, h)), None)
                if match is None and numbers.get(order.get(heading, ""), "") in have and (language != "english" or not numbers[order[heading]].isascii()):
                    match = numbers[order[heading]]
                if match is None and OPTIONAL_RE.search(heading) and any(same_heading(heading, s) for s in skipped):
                    continue
                if match is None:
                    errors.append(f"docs/{path.name}: section '{heading}' is missing" + (f". If it does not apply, write one line: 'Not needed here: {heading} (reason)'" if OPTIONAL_RE.search(heading) else ""))
                elif not has_words(have[match]):
                    errors.append(f"docs/{path.name}: section '{heading}' is empty")
        fenced = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), body, flags=re.DOTALL)
        for number, line in enumerate(fenced.splitlines(), 1):
            hit = PLACEHOLDER_RE.search(HTML_TAG_RE.sub("", line))
            if hit:
                errors.append(f"docs/{path.name}:{number}: unfinished text {hit.group(0)}")
                break
    if not combined:
        return errors

    # The documents must talk about this project, not about anything.
    for t in tracker.tech_in_use(data):
        if tracker.text(t.get("name")).lower() not in combined.lower():
            errors.append(f"technology '{t.get('name')}' is in the approved plan but in none of the documents")
    plan_doc = next((p for name, p in sorted(present.items()) if name.startswith("07-build-plan")), None)
    if plan_doc:
        body = read(plan_doc)
        for r in tracker.in_scope(data):
            if not re.search(rf"\b{re.escape(tracker.text(r.get('id')))}\b", body):
                errors.append(f"docs/{plan_doc.name}: {r.get('id')} ({tracker.text(r.get('text'))}) is in no build slice")
    for r in tracker.items(data, "requirements"):
        if r.get("scope") in ("later", "out") and plan_doc:
            for number, line in enumerate(read(plan_doc).splitlines(), 1):
                if re.search(rf"\b{re.escape(tracker.text(r.get('id')))}\b", line) and not re.search(r"(?i)\b(later|out|not|excluded|future)\b", line):
                    errors.append(f"docs/{plan_doc.name}:{number}: builds {r.get('id')}, which the user put '{r.get('scope')}'")
    ram = tracker.text((data.get("server") or {}).get("ram_gb"))
    if re.fullmatch(r"[\d.]+", ram) and not re.search(rf"\b{re.escape(ram)}\s*Gi?B", combined, re.IGNORECASE):
        errors.append(f"the documents do not mention the approved server size ({ram} GB memory)")
    return errors


def pack_errors(root: Path, data: dict[str, Any]) -> list[str]:
    stale = [name for name, body in render_pack.outputs(root, data).items() if not (root / "docs" / name).is_file() or read(root / "docs" / name) != body]
    return [f"docs/{name} does not match docs/project.json. Run: project.py render" for name in stale]


def agents_errors(root: Path, data: dict[str, Any]) -> list[str]:
    path = root / "AGENTS.md"
    if not path.is_file():
        return ["AGENTS.md (the rules for coding agents) is missing"]
    body = read(path)
    errors = []
    hit = PLACEHOLDER_RE.search(HTML_TAG_RE.sub("", re.sub(r"```.*?```", "", body, flags=re.DOTALL)))
    if hit:
        errors.append(f"AGENTS.md: unfinished text {hit.group(0)}")
    for t in tracker.tech_in_use(data):
        if tracker.text(t.get("name")).lower() not in body.lower():
            errors.append(f"AGENTS.md does not list the approved technology '{t.get('name')}'")
    env = root / ".env.example"
    if env.is_file():
        for key in re.findall(r"(?m)^([A-Z][A-Z0-9_]*)=", read(env)):
            if key not in body:
                errors.append(f"AGENTS.md does not list the setting {key} from .env.example")
    return errors


def support_cycles() -> dict[str, list[dict[str, Any]]]:
    try:
        facts = json.loads(read(SKILL_DIR / "kb" / "facts.json"))
    except (OSError, ValueError):
        return {}
    return {f["eol_slug"]: f.get("cycles") or [] for f in facts.get("products", []) if f.get("eol_slug")}


def end_of_support(image: str, version: str, cycles: dict[str, list[dict[str, Any]]]) -> str | None:
    slug = IMAGE_SLUGS.get(image, image)
    parts = version.split(".")
    for size in (2, 1):
        name = ".".join(parts[:size])
        for c in cycles.get(slug, []):
            if str(c.get("cycle")) == name:
                end = c.get("eol")
                return end if isinstance(end, str) else ("ended" if end is True else None)
    return None


def code_errors(root: Path, data: dict[str, Any], today: datetime.date) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    files = prove.source_files(root)
    real = {p.resolve() for p in files}
    if not any(p.suffix in CODE_SUFFIXES and p.relative_to(root).parts[0] not in ("proof", "test", "tests") for p in files):
        errors.append("there is no program code in this project")
    for t in tracker.tech_in_use(data):
        name, proof = tracker.text(t.get("name")), t.get("proof_in_code") or {}
        target = tracker.text(proof.get("file"))
        needle = tracker.text(proof.get("contains"))
        if not target or not needle:
            if tracker.text(t.get("not_in_code_because")):
                warnings.append(f"'{name}' cannot be seen in the code: {tracker.text(t['not_in_code_because'])}. Tell the user how they can check it")
            else:
                errors.append(f"'{name}' has no proof_in_code (file + text that shows it is really used)")
            continue
        path = (root / target).resolve()
        if path not in real or needle.lower() not in read(path).lower():
            errors.append(f"'{name}' is in the approved plan but '{needle}' is not in {target}. Build it, or record the change and ask the user")
    cycles = support_cycles()
    for path in files:
        if path.stat().st_size > 1_000_000:
            continue
        rel, body = path.relative_to(root), None
        is_test = bool(re.search(r"(^|[/._-])(tests?|spec|mocks?|fixtures?|proof|examples?)([/._-]|$)", str(rel).lower()))
        config = path.name.lower().startswith(("dockerfile", "containerfile", "compose", "docker-compose")) or path.suffix in {".yml", ".yaml", ".env", ".toml"}
        if path.suffix in CODE_SUFFIXES or config or path.suffix in {".json", ".sh", ".ini", ".conf"}:
            body = read(path)
        if body is None:
            continue
        if not is_test:
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(body):
                    errors.append(f"{rel}: contains a {label}")
        if config:
            for image, version in sorted(set(IMAGE_RE.findall(body))):
                end = end_of_support(image, version, cycles)
                if end == "ended" or (end and datetime.date.fromisoformat(end) <= today):
                    errors.append(f"{rel}: {image} {version} no longer gets security fixes (support ended {end})")
                elif end and (datetime.date.fromisoformat(end) - today).days < 180:
                    warnings.append(f"{rel}: {image} {version} support ends {end}; choose a newer version")
            if not is_test and FALLBACK_SECRET_RE.search(body):
                errors.append(f"{rel}: has a built-in default password or secret; it must refuse to start without one")
        if path.suffix in CODE_SUFFIXES and not is_test:
            if PREFILLED_PASSWORD_RE.search(body):
                errors.append(f"{rel}: a ready-made password is in the code or on the screen")
            for number, line in enumerate(body.splitlines(), 1):
                hit = HALF_BUILT_RE.search(line)
                if hit and not re.search(r"(?i)placeholder\s*[=:]", line):
                    warnings.append(f"{rel}:{number}: may be unfinished ('{hit.group(0)}')")
                    break
    if (root / ".env").is_file():
        ignore = root / ".gitignore"
        if not ignore.is_file() or not re.search(r"(?m)^/?\.env\b|^\.env\*|^\*\.env", read(ignore)):
            errors.append(".env is not in .gitignore, so passwords could be published")
    return errors, warnings


def proof_errors(root: Path, data: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Returns (errors, checks the user agreed to skip)."""
    errors, skipped = [], []
    done, now = prove.results(root), prove.source_fingerprint(root)
    listed = {tracker.text(p.get("id")): p for p in tracker.items(data, "proofs")}
    for pid, p in listed.items():
        why = prove.problem(root, data, pid, done, now)
        if why:
            errors.append(f"proof {pid} ({tracker.text(p.get('what'))}) {why}")
    waived = {w.get("kind"): w for w in tracker.items(data, "waivers") if tracker.text(w.get("reason")) and tracker.text(w.get("quote"))}
    for kind, meaning in prove.KINDS.items():
        if any(p.get("kind") == kind for p in listed.values()):
            continue
        if kind in waived:
            skipped.append(f"not proven: {meaning}. Reason: {waived[kind]['reason']}. The user said: \"{waived[kind]['quote']}\"")
        else:
            errors.append(f"no '{kind}' proof: {meaning}. Add one, or ask the user if it may be skipped and record their words in 'waivers'")
    for r in tracker.in_scope(data):
        ids = render_pack.proof_ids(data, r)
        if not ids:
            errors.append(f"{r.get('id')} ({tracker.text(r.get('text'))}) has no test")
        for pid in [i for i in ids if i not in listed]:
            errors.append(f"{r.get('id')}: test {pid} is not in the proofs list")
    return errors, skipped


def missing_code(root: Path, data: dict[str, Any]) -> list[str]:
    """The deep dive says where the code of each part is. At the end it must really be there."""
    found = []
    for p in architecture.section(data, "parts"):
        place = tracker.text(p.get("code"))
        if place:
            path = (root / place).resolve()
            if not path.is_relative_to(root.resolve()) or not path.exists():
                found.append(f"architecture part '{tracker.text(p.get('id'))}': its code '{place}' is not in the project. Correct 'code', or build it")
    return found


def verify(root: Path, phase: str = "plan", today: datetime.date | None = None) -> dict[str, Any]:
    report: dict[str, Any] = {"phase": phase, "errors": [], "warnings": [], "skipped": []}
    try:
        data = tracker.load(root)
    except (FileNotFoundError, ValueError) as exc:
        report["errors"].append(str(exc))
        data = None
    if data is not None:
        report["errors"] += tracker.check_gate(root, data, "plan")
        report["errors"] += pack_errors(root, data)
        report["errors"] += document_errors(root, data, phase)
        report["errors"] += agents_errors(root, data)
        for path in (root / "docs").rglob("*.md"):
            report["errors"] += [f"{path.relative_to(root)}: contains a {label}" for label, pattern in SECRET_PATTERNS if pattern.search(read(path))]
        if phase == "launch":
            errors, report["warnings"] = code_errors(root, data, today or datetime.date.today())
            report["errors"] += errors + missing_code(root, data)
            errors, report["skipped"] = proof_errors(root, data)
            report["errors"] += errors
    bad = bool(report["errors"])
    if phase == "plan":
        report["verdict"] = "NOT READY" if bad else "READY TO BUILD"
    else:
        report["verdict"] = "NO-GO" if bad else ("CONDITIONAL GO" if report["skipped"] else "GO")
    report["passed"] = not bad
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check approvals, documents, code and proofs.")
    parser.add_argument("project_dir")
    parser.add_argument("--phase", choices=["plan", "launch"], default="plan")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    tracker.any_language_output()
    report = verify(Path(args.project_dir).resolve(), args.phase)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{args.phase.upper()} CHECK: {report['verdict']}")
        for key, title in (("errors", "Must be fixed"), ("skipped", "Skipped with the user's agreement (tell them again)"), ("warnings", "Please look at")):
            if report[key]:
                print(f"\n{title} ({len(report[key])}):")
                print("\n".join(f"  - {line}" for line in report[key]))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
