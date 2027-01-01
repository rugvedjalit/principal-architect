#!/usr/bin/env python3
"""
Project tracker: requirements, approvals, decisions, changes (zero dependencies).
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

docs/project.json is the single record of what the user asked for and agreed to.
Agents edit that file directly; this script checks it and turns it into the
plain-language plan pack.

  project.py init    <project_dir>                      start a new record
  project.py status  <project_dir>                      where are we, what next
  project.py check   <project_dir> --gate scope --ready ready to show the user?
  project.py check   <project_dir> --gate scope         has the user approved it?
  project.py approve <project_dir> --gate scope --quote "the user's own words"
  project.py render  <project_dir>                      write the plan pack
  project.py fields  scope | plan | build | <part>      how to fill a part, with an example
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lookup_kb  # noqa: E402

SKILL_DIR = Path(__file__).resolve().parent.parent
GATES = ("scope", "plan", "launch")

# Every one of these must be answered (or assumed after asking twice) before
# the scope is approved: each one changes what gets built, where, or the price.
REQUIRED_TOPICS = {
    "scope": "which features are wanted now, later, or not at all",
    "scale": "how many people use it, how often, and the busiest time",
    "hosting": "where it will run, and whether a server or cloud account already exists",
    "budget": "how much can be spent to start and per month",
    "operations": "who will install it, look after it and fix it",
    "data": "what private details about people it holds, which country, and how long to keep them",
}

# Kinds of data. Files are kept in file storage, and the database keeps only the
# facts about them (name, owner, size, place), so a backup stays small and fast.
FILE_KINDS = ("image", "video", "audio", "pdf", "document", "medical-image", "3d")
DATA_KINDS = ("records", "money", "text", *FILE_KINDS, "map", "sensor", "events", "search", "vector", "graph", "session", "other")


def any_language_output() -> None:
    """Windows consoles may not know every letter; never crash because of that."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")


def project_file(root: Path) -> Path:
    return root / "docs" / "project.json"


def load(root: Path) -> dict[str, Any]:
    path = project_file(root)
    if not path.is_file():
        raise FileNotFoundError(f"{path} not found. Start with: project.py init {root}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("docs/project.json must contain one JSON object")
    return tidy(data)


def new_enough(data: dict[str, Any], needed: tuple[int, int] = (2, 1)) -> bool:
    """Older records keep their own rules: 2.0 has no 'format' and no data map, 2.1 has no stack layers, 2.2 no deep dive, 2.3 no end-to-end picture."""
    return tuple(int(n) for n in re.findall(r"\d+", text(data.get("format")))[:2]) >= needed


# The parts of a tech stack, in the order a request travels through them.
LAYERS = {
    "screens": "UI framework", "app": "Backend", "database": "Database", "cache": "Cache and queue", "files": "Files and photos",
    "login": "Login and security", "web": "Web server", "services": "Outside services", "hosting": "Server and hosting",
    "operate": "Backup and monitoring", "tools": "Build and test tools",
}


def industries() -> list[str]:
    return sorted(p.stem for p in (SKILL_DIR / "industries").glob("*.md"))


LISTS_OF_WORDS = {"requirements": ("pages", "proof"), "questions": ("decides",), "changes": ("affects", "updated", "old_terms"), "proofs": ("proves",)}


def number(value: Any, default: int = 0) -> int:
    found = re.search(r"\d+", text(value))
    return int(found.group()) if found else default


def words(value: Any) -> list[str]:
    """A list of non-empty texts, also when someone wrote one text instead of a list."""
    values = value if isinstance(value, list) else [] if value is None else [value]
    return [text(v) for v in values if text(v)]


def tidy(data: dict[str, Any]) -> dict[str, Any]:
    """Accept small mistakes in the record (text instead of a list, "Tier 2" instead of 2)."""
    for key in ("project", "server", "cost", "look", "gates"):
        if not isinstance(data.get(key) or {}, dict):
            raise ValueError(f"docs/project.json: '{key}' must be an object {{...}}")
        data[key] = data.get(key) or {}
    for gate, record in data["gates"].items():
        data["gates"][gate] = record if isinstance(record, dict) else {}
    if "tier" in data["project"]:
        data["project"]["tier"] = min(3, max(1, number(data["project"]["tier"], 1)))
    for key, fields in LISTS_OF_WORDS.items():
        for entry in items(data, key):
            for field in fields:
                if field in entry:
                    entry[field] = words(entry[field])
    if "industry" in data["project"]:
        names = re.split(r"[,;]|\band\b", " , ".join(words(data["project"]["industry"])).lower())
        data["project"]["industry"] = [re.sub(r"[\s_]+", "-", n.strip().split("/")[-1].removesuffix(".md")) for n in names if n.strip()]
    for q in items(data, "questions"):
        if "asked_times" in q:
            q["asked_times"] = number(q["asked_times"])
    return data


def save(root: Path, data: dict[str, Any]) -> None:
    project_file(root).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def items(data: dict[str, Any], key: str) -> list[dict[str, Any]]:
    value = data.get(key) or []
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def text(value: Any) -> str:
    return "" if value is None else str(value).strip()


def in_scope(data: dict[str, Any]) -> list[dict[str, Any]]:
    return [r for r in items(data, "requirements") if r.get("scope") == "in"]


def tech_in_use(data: dict[str, Any]) -> list[dict[str, Any]]:
    return [t for t in items(data, "technologies") if t.get("status", "in-use") == "in-use"]


def _labels(page: dict[str, Any]) -> list[str]:
    """What a screen offers: fields, columns and buttons, without the sample data."""
    found = []
    for b in items(page, "blocks"):
        found += [text(f.get("label")) for f in items(b, "fields")] + words(b.get("columns")) + [text(x.get("label")) for x in items(b, "buttons")]
    return found


def fingerprint(data: dict[str, Any], gate: str) -> str:
    """Hash of what the user approved, so later silent edits are noticed."""
    if gate == "scope":
        payload: Any = {
            "mode": text((data.get("project") or {}).get("mode")),
            "requirements": sorted([text(r.get("id")), text(r.get("text")), text(r.get("scope"))] for r in items(data, "requirements")),
        }
    else:
        server = data.get("server") or {}
        cost = data.get("cost") or {}
        project = data.get("project") or {}
        payload = {
            "size": [text(project.get("tier")), text(project.get("has_ui", True))],
            "scope": fingerprint(data, "scope"),
            "tech": sorted([text(t.get("name")), text(t.get("monthly_cost"))] for t in tech_in_use(data)),
            "decisions": sorted([text(d.get("id")), text(d.get("pick"))] for d in items(data, "decisions") if d.get("door") == "one-way"),
            "server": [text(server.get(k)) for k in ("where", "vcpu", "ram_gb", "disk_gb", "os")],
            "cost": [text(cost.get(k)) for k in ("currency", "monthly_low", "monthly_high", "one_time")],
            "pages": sorted([text(p.get("id")), text(p.get("name")), _labels(p)] for p in items(data, "pages")),
            "flows": [[text(n.get("label")) for n in items(f, "nodes")] for f in items(data, "flows")],
            "to_arrange": sorted(text(a.get("what")) for a in items(data, "to_arrange")),
        }
        if new_enough(data, (2, 2)):  # a small update (18.7 to 18.8) is fine, another main version needs a new yes
            payload["stack"] = sorted([text(t.get("name")), text(t.get("layer")), "".join(re.findall(r"\d+", text(t.get("version")))[:1])] for t in tech_in_use(data))
        if items(data, "data_map"):
            payload["data_map"] = sorted([*(text(d.get(k)) for k in ("what", "home", "keep", "backup")), sorted([text(c.get("where")), text(c.get("max_age"))] for c in items(d, "copies"))] for d in items(data, "data_map"))
        if items(data, "rules"):
            payload["rules"] = sorted([text(r.get("rule")), text(r.get("we_do"))] for r in items(data, "rules"))
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------- checks


def _duplicate_ids(data: dict[str, Any]) -> list[str]:
    errors = []
    for key in ("requirements", "questions", "decisions", "pages", "changes", "proofs"):
        seen: set[str] = set()
        for entry in items(data, key):
            ident = text(entry.get("id"))
            if not ident:
                errors.append(f"{key}: an entry has no id")
            elif ident in seen:
                errors.append(f"{key}: id {ident} is used twice")
            seen.add(ident)
    return errors


def not_objects(data: dict[str, Any], *keys: str) -> list[str]:
    """Plain texts in these lists would silently disappear from the plan."""
    errors = []
    for key in keys:
        value = data.get(key)
        if value and (not isinstance(value, list) or len(items(data, key)) != len(value)):
            errors.append(f"{key}: every entry must be an object {{...}}, not a plain text (see: fields {key})")
    return errors


def scope_ready(data: dict[str, Any]) -> list[str]:
    errors = not_objects(data, "users", "questions", "requirements") + _duplicate_ids(data)
    project = data.get("project") or {}
    for field in ("name", "one_line"):
        if not text(project.get(field)):
            errors.append(f"project.{field} is empty")
    if project.get("mode") not in ("plan-only", "plan-and-build"):
        errors.append("project.mode must be 'plan-only' or 'plan-and-build' (ask the user which one they want)")
    if new_enough(data):
        known, chosen = industries(), words(project.get("industry"))
        if not chosen or len(chosen) > 2 or set(chosen) - set(known):
            errors.append(f"project.industry: choose one or two of {', '.join(known)}, and read that file in industries/")
    if not any(text(u.get("name")) and text(u.get("does")) for u in items(data, "users")):
        errors.append("users: list who uses it and what each one does")

    reqs = items(data, "requirements")
    if not in_scope(data):
        errors.append("requirements: nothing is marked scope 'in'")
    for r in reqs:
        rid = text(r.get("id"))
        if not text(r.get("text")):
            errors.append(f"{rid}: requirement has no text")
        if r.get("scope") not in ("in", "later", "out"):
            errors.append(f"{rid}: scope must be 'in', 'later' or 'out'")
        if r.get("source") not in ("user", "suggested"):
            errors.append(f"{rid}: source must be 'user' (they asked) or 'suggested' (your idea)")
        if r.get("source") == "user" and not text(r.get("quote")):
            errors.append(f"{rid}: source is 'user' but there is no quote of the user's words. If they never said it, mark it 'suggested'")

    ours = [r for r in in_scope(data) if r.get("source") == "suggested"]
    if len(ours) > max(3, len(in_scope(data)) - len(ours)):
        errors.append(f"requirements: {len(ours)} items marked 'in' are your ideas, more than the user asked for. Move some to 'later'")

    questions = items(data, "questions")
    for q in questions:
        if len(q.get("decides") or []) > 2:
            errors.append(f"{text(q.get('id'))}: one question cannot settle {len(q['decides'])} topics. Split it, and save each answer on its own")
        if not text(q.get("ask")):
            errors.append(f"{text(q.get('id'))}: save the full question in 'ask' (and its choices in 'options')")
        if re.fullmatch(r"[a-zA-Z](\s*[,+]\s*[a-zA-Z])*", text(q.get("answer"))):
            errors.append(f"{text(q.get('id'))}: write the answer in full words, not just '{text(q.get('answer'))}'")
    for topic, meaning in REQUIRED_TOPICS.items():
        about = [q for q in questions if topic in (q.get("decides") or [])]
        if not about:
            errors.append(f"questions: nothing covers '{topic}' ({meaning})")
            continue
        for q in about:
            qid, status = text(q.get("id")), q.get("status")
            if status == "answered":
                if not text(q.get("answer")):
                    errors.append(f"{qid}: marked answered but the answer is empty")
            elif status == "assumed":
                if number(q.get("asked_times")) < 2:
                    errors.append(f"{qid} ({topic}): skipped questions must be asked again before you assume an answer")
                if not text(q.get("answer")):
                    errors.append(f"{qid}: write down the assumption in 'answer'")
            else:
                errors.append(f"{qid} ({topic}): still unanswered. Ask again: {text(q.get('ask'))}")
    return errors


COMMON_WORDS = set("a an the and or on in of for to with your our own my server servers disk folder folders database databases db storage store object file files cloud managed hosted text search index cache app application system service local main primary".split())
FILE_PLACE = re.compile(r"storage|bucket|folder|disk|blob|files|spaces|repository|\bs3\b|\br2\b|(^|\s)/\w|[a-z]:\\", re.IGNORECASE)
OWN_FOLDER = re.compile(r"folder|repository|(^|\s)/\w|[a-z]:\\", re.IGNORECASE)


def _name_words(name: str) -> set[str]:
    found = {w.strip(".'\"`") for w in re.split(r"[\s/(),+:;|&]+", name.lower())}
    return {w for w in found if w and not re.fullmatch(r"v?[\d.x]+", w)}


def _same_part(a: str, b: str) -> bool:
    """'PostgreSQL 18' and 'PostgreSQL text search' are the same part; 'Go' and 'MongoDB' are not."""
    first, second = _name_words(a), _name_words(b)
    return bool((first & second) - COMMON_WORDS) or bool(first and first == second)


def data_map_errors(data: dict[str, Any]) -> list[str]:
    """Every kind of data has one home, every copy can be rebuilt."""
    entries = items(data, "data_map")
    if not entries:
        return not_objects(data, "data_map") + ["data_map: list each kind of data, where it is kept and how it is backed up (see: fields data_map)"]
    errors = not_objects(data, "data_map")
    parts = [text(t.get("name")) for t in tech_in_use(data)]
    databases = [text(d.get("home")) for d in entries if d.get("kind") not in FILE_KINDS]
    seen: set[str] = set()
    for d in entries:
        what, home, kind = text(d.get("what")) or "?", text(d.get("home")), d.get("kind")
        if what.lower() in seen:
            errors.append(f"data '{what}': listed twice. Each kind of data has exactly one home; put the others under 'copies'")
        seen.add(what.lower())
        for field in ("what", "home", "size", "keep", "backup"):
            if not text(d.get(field)):
                errors.append(f"data '{what}': '{field}' is empty")
        if kind not in DATA_KINDS:
            errors.append(f"data '{what}': kind must be one of {', '.join(DATA_KINDS)}")
        if home and not OWN_FOLDER.search(home) and not any(_same_part(home, name) for name in parts):
            errors.append(f"data '{what}': its home '{home}' is not in the technology list (for files on your own server write 'server disk folder ...')")
        if kind in FILE_KINDS and not FILE_PLACE.search(home) and any(_same_part(home, db) for db in databases) and not text(d.get("why_here")):
            errors.append(f"data '{what}': files belong in file storage, not inside the database. Change 'home', or explain in 'why_here' (for example: 50 small logos)")
        errors += [f"data '{what}': {e}" for e in not_objects(d, "copies")]
        for copy in items(d, "copies"):
            where = text(copy.get("where"))
            if not any(_same_part(where, name) for name in parts):
                errors.append(f"data '{what}': the copy in '{where or '?'}' is not in the technology list")
            for field, meaning in (("updated_by", "what keeps it up to date"), ("max_age", "how old it may be"), ("rebuild", "how to make it again from the home")):
                if not text(copy.get(field)):
                    errors.append(f"data '{what}': copy in '{where or '?'}': '{field}' is empty ({meaning})")
    return errors


# Roughly what one unit is worth in US dollars (2027-01). Only used to notice prices
# that cannot be true, so small changes do not matter.
DOLLARS = {"USD": 1.0, "$": 1.0, "EUR": 1.1, "€": 1.1, "GBP": 1.25, "£": 1.25, "INR": 0.011, "RS": 0.011, "₹": 0.011}
LOWEST_PER_GB = 0.7  # even the cheapest provider asks more than this for 1 GB of memory a month


def price_errors(data: dict[str, Any]) -> list[str]:
    """A price is found, not wished: it must not be bent to fit the budget."""
    server, cost = data.get("server") or {}, data.get("cost") or {}
    memory = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:GB)?\s*", text(server.get("ram_gb")), re.IGNORECASE)
    if server.get("already_owned") or not memory:
        return []
    errors = []
    source = text(server.get("price_from"))
    if not re.search(r"\d", source) or len(source) < 12:
        errors.append("server.price_from is empty: name a real machine of this size with its price and where you read it (lookup_kb.py --domain hosting), or the quote. If the real provider is not known yet, use the nearest one and say so")
    low = re.search(r"\d[\d,]*(?:\.\d+)?", text(cost.get("monthly_low")))
    rate = DOLLARS.get(text(cost.get("currency")).upper().rstrip("."))
    if low and rate and "free" not in source.lower() and float(low.group().replace(",", "")) * rate < float(memory.group(1)) * LOWEST_PER_GB:
        errors.append(f"cost.monthly_low is too good to be true for a rented server with {text(server.get('ram_gb'))} GB memory. Write the real price. If it is above the user's budget, say so and offer a smaller plan")
    return errors


def rule_errors(data: dict[str, Any]) -> list[str]:
    if not isinstance(data.get("rules"), list):
        return ["rules: list the laws and official rules that touch this project and what we do about each (write [] only if there are none)"]
    return not_objects(data, "rules") + [
        f"rule '{text(r.get('rule')) or '?'}': '{field}' is empty"
        for r in items(data, "rules") for field in ("rule", "why", "we_do", "source") if not text(r.get(field))
    ]


def stopped(name: str) -> str | None:
    """Why this tool is on the list of old tools, and what to use instead."""
    try:
        products = json.loads((SKILL_DIR / "kb" / "sources.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    plain = re.sub(r"[\s\d.]+$", "", name).lower()
    known = next((text(p["stopped"]) for p in products if p.get("stopped") and text(p.get("product")).lower() == plain), None)
    old = None if known else lookup_kb.retired(name)
    return f"{old.get('stopped') or 'it is old and a better choice exists'} (use {old['use_instead']})" if old else known


def support_ended(name: str, version: str) -> str | None:
    """The date security fixes stopped for this version, if our checked table knows it."""
    try:
        products = json.loads((SKILL_DIR / "kb" / "facts.json").read_text(encoding="utf-8")).get("products", [])
    except (OSError, ValueError):
        return None
    plain = re.sub(r"[\s\d.]+$", "", name).lower()
    numbers = re.search(r"\d+(?:\.\d+)*", version)
    cycles = next((p["cycles"] for p in products if text(p.get("product")).lower() == plain and p.get("cycles")), [])
    parts = numbers.group().split(".") if numbers else []
    for size in range(min(len(parts), 3), 0, -1):
        for c in cycles:
            if text(c.get("cycle")) == ".".join(parts[:size]):
                end = c.get("eol")
                return text(end) if isinstance(end, str) and end <= datetime.date.today().isoformat() else "an earlier date" if end is True else None
    return None


def stack_errors(data: dict[str, Any]) -> list[str]:
    """The whole stack is named, with versions that still get security fixes."""
    errors, used, notes = [], set(), data.get("stack_notes") if isinstance(data.get("stack_notes"), dict) else {}
    for t in tech_in_use(data):
        name, layer, version = text(t.get("name")) or "?", text(t.get("layer")), text(t.get("version"))
        used.add(layer)
        if layer not in LAYERS:
            errors.append(f"technology '{name}': 'layer' must be one of {', '.join(LAYERS)}")
        over = stopped(name)
        if over and not text(t.get("keep_because")):
            errors.append(f"technology '{name}' is on the list of old tools: {over}. Choose another one. Only if the user's existing system already runs on it, or the user insists: write 'keep_because' with the reason and the plan to move away")
        if version.lower() == "service":
            continue
        if not re.search(r"\d", version):
            errors.append(f"technology '{name}': 'version' needs the number you will use, looked up and not from memory (write 'service' for something an outside company runs)")
            continue
        if not text(t.get("supported_until")):
            errors.append(f"technology '{name}': 'supported_until' is empty (the date security fixes end, or 'no date published')")
        ended = support_ended(name, version)
        if ended:
            errors.append(f"technology '{name}': version {version} gets no security fixes since {ended}; choose a supported one")
    needed = (["screens"] if (data.get("project") or {}).get("has_ui", True) else []) + ["app", "database"]
    for layer in needed:
        if layer not in used and not text(notes.get(layer)):
            errors.append(f"technologies: nothing is chosen for '{layer}' ({LAYERS[layer]}). Add it, or say in stack_notes.{layer} why this project needs none")
    return errors


def plan_ready(data: dict[str, Any]) -> list[str]:
    errors = scope_ready(data) + not_objects(data, "technologies", "decisions", "to_arrange", "flows", "pages")
    page_ids = {text(p.get("id")) for p in items(data, "pages")}
    has_ui = (data.get("project") or {}).get("has_ui", True)

    for r in in_scope(data):
        rid = text(r.get("id"))
        if not text(r.get("feature")):
            errors.append(f"{rid}: no 'feature' says how this request will be met")
        pages = r.get("pages") or []
        for pid in pages:
            if pid not in page_ids:
                errors.append(f"{rid}: page {pid} does not exist")
        if has_ui and not pages and not text(r.get("no_page_reason")):
            errors.append(f"{rid}: no page shows this feature (add pages, or a no_page_reason)")

    if not tech_in_use(data):
        errors.append("technologies: the list is empty")
    for t in tech_in_use(data):
        for field in ("name", "job", "why", "kind", "monthly_cost"):
            if text(t.get(field)) == "":
                errors.append(f"technology '{text(t.get('name')) or '?'}': '{field}' is empty")

    if new_enough(data):
        errors += data_map_errors(data) + rule_errors(data) + price_errors(data)
    if new_enough(data, (2, 2)):
        errors += stack_errors(data)

    server = data.get("server") or {}
    for field in ("where", "vcpu", "ram_gb", "disk_gb", "os"):
        if text(server.get(field)) == "":
            errors.append(f"server.{field} is empty (use capacity_estimator.py; write 'managed by provider' if there is no server)")
    cost = data.get("cost") or {}
    for field in ("currency", "monthly_low", "monthly_high", "assumptions", "price_date"):
        if text(cost.get(field)) == "":
            errors.append(f"cost.{field} is empty")

    if not isinstance(data.get("to_arrange"), list):
        errors.append("to_arrange: list what the user must buy, register or prepare, and how long it takes (write [] only if there is nothing)")
    for a in items(data, "to_arrange"):
        for field in ("what", "why", "who", "time"):
            if not text(a.get(field)):
                errors.append(f"to_arrange '{text(a.get('what')) or '?'}': '{field}' is empty")

    kinds = set()
    for flow in items(data, "flows"):
        kinds.add(flow.get("kind"))
        nodes = {text(n.get("id")) for n in items(flow, "nodes")}
        linked: set[str] = set()
        if len(nodes) < 3:
            errors.append(f"flow '{text(flow.get('title'))}': needs at least 3 boxes")
        for e in items(flow, "edges"):
            for end in (text(e.get("from")), text(e.get("to"))):
                if end not in nodes:
                    errors.append(f"flow '{text(flow.get('title'))}': arrow points to unknown box '{end}'")
                linked.add(end)
        for lonely in sorted(nodes - linked):
            errors.append(f"flow '{text(flow.get('title'))}': box '{lonely}' is not connected")
    for kind, meaning in (("journey", "what people do, step by step"), ("system", "how the software parts connect")):
        if kind not in kinds:
            errors.append(f"flows: missing a '{kind}' flowchart ({meaning})")
    parts = [{n.get("kind") for n in items(f, "nodes")} for f in items(data, "flows") if f.get("kind") == "system"]
    if parts and not any({"system", "data"} <= found for found in parts):
        errors.append("flows: no 'system' flowchart shows the software parts: devices, application (kind 'system'), stored data or files (kind 'data'), backup, and how they connect")

    if new_enough(data, (2, 3)) or data.get("architecture"):
        import architecture  # local import: architecture imports this module

        errors += architecture.errors(data)

    if has_ui:
        if not page_ids:
            errors.append("pages: list every screen")
        used = {pid for r in in_scope(data) for pid in (r.get("pages") or [])}
        for p in items(data, "pages"):
            pid = text(p.get("id"))
            for field in ("name", "user", "purpose"):
                if not text(p.get(field)):
                    errors.append(f"page {pid}: '{field}' is empty")
            if not items(p, "blocks"):
                errors.append(f"page {pid}: no 'blocks', so the preview would be empty")
            if pid not in used and not text(p.get("why_needed")):
                errors.append(f"page {pid}: no approved requirement needs it. Remove it, or explain in 'why_needed'")
            for target in _targets(p):
                if target not in page_ids:
                    errors.append(f"page {pid}: a button goes to unknown page '{target}'")
    for d in items(data, "decisions"):
        did = text(d.get("id"))
        for field in ("topic", "pick", "why", "runner_up"):
            if not text(d.get(field)):
                errors.append(f"{did}: '{field}' is empty")
        if d.get("door") not in ("one-way", "two-way"):
            errors.append(f"{did}: door must be 'one-way' (hard to undo) or 'two-way'")
        errors += _confirmation_errors(data, d)
    return errors


def _targets(page: dict[str, Any]) -> list[str]:
    found = []
    for block in items(page, "blocks"):
        if text(block.get("goto")):
            found.append(text(block["goto"]))
        for b in items(block, "buttons"):
            if text(b.get("goto")):
                found.append(text(b["goto"]))
    return found


def _confirmation_errors(data: dict[str, Any], decision: dict[str, Any]) -> list[str]:
    """A 'confirmed' label must point to something the user really answered."""
    did, by = text(decision.get("id")), text(decision.get("confirmed_by"))
    if decision.get("door") != "one-way" and not by:
        return []
    if by == "plan":
        return []  # shown in the plan pack; the plan approval covers it
    question = next((q for q in items(data, "questions") if text(q.get("id")) == by), None)
    if not question:
        return [f"{did}: hard to undo, so the user must agree. Set confirmed_by to 'plan' (they approve it in the plan pack) or to the id of the question they answered; '{by}' is neither"]
    if question.get("status") != "answered" or text(decision.get("topic")) not in (question.get("decides") or []):
        return [f"{did}: says the user confirmed it in {by}, but {by} did not ask about '{text(decision.get('topic'))}'"]
    return []


def approval_errors(data: dict[str, Any], gate: str) -> list[str]:
    record = (data.get("gates") or {}).get(gate) or {}
    if record.get("status") != "approved" or not text(record.get("quote")):
        return [f"the user has not approved the {gate}. Show it, ask, and STOP until they reply"]
    if gate != "launch" and record.get("fingerprint") != fingerprint(data, gate):
        return [f"the {gate} was changed after the user approved it. Show the difference and ask again"]
    return []


def change_errors(root: Path, data: dict[str, Any]) -> list[str]:
    """New facts must reach every document they touch, and old facts must go."""
    errors = []
    docs = [p for p in (root / "docs").rglob("*.md") if "proof" not in p.relative_to(root / "docs").parts[:-1]]
    if (root / "AGENTS.md").is_file():
        docs.append(root / "AGENTS.md")
    for c in items(data, "changes"):
        cid = text(c.get("id"))
        if not text(c.get("fact")):
            errors.append(f"{cid}: write the new fact")
        affects = c.get("affects") or []
        if not affects:
            errors.append(f"{cid}: list which documents it affects")
        for name in c.get("updated") or []:
            if not any((root / folder / name).is_file() for folder in ("", "docs")):
                errors.append(f"{cid}: says {name} was updated, but that file does not exist")
        for name in sorted(set(affects) - set(c.get("updated") or [])):
            errors.append(f"{cid}: {name} has not been updated for: {text(c.get('fact'))}")
        for term in words(c.get("old_terms")):
            pattern = re.compile(re.escape(text(term)), re.IGNORECASE)
            for path in docs:
                body = path.read_text(encoding="utf-8", errors="ignore")
                if path.name == "00-REQUIREMENTS.md":
                    body = body.split("\n## Changes since the start")[0]  # the history may name the old fact
                for number_, line in enumerate(body.splitlines(), 1):
                    if pattern.search(line) and "no longer" not in line.lower() and "instead of" not in line.lower():
                        errors.append(f"{cid}: {path.relative_to(root)}:{number_} still says '{term}'")
                        break
    return errors


def check_gate(root: Path, data: dict[str, Any], gate: str, ready_only: bool = False) -> list[str]:
    if gate == "scope":
        errors = scope_ready(data)
        return errors if ready_only else errors + approval_errors(data, "scope")
    errors = plan_ready(data) + approval_errors(data, "scope") + change_errors(root, data)
    if gate == "plan":
        return errors if ready_only else errors + approval_errors(data, "plan")
    errors += approval_errors(data, "plan")
    return errors if ready_only else errors + approval_errors(data, "launch")


# ---------------------------------------------------------------- commands


FIELDS = {
    "project": "mode: plan-only | plan-and-build. tier: 1, 2 or 3. has_ui: true | false. industry: one or two file names from industries/, without .md",
    "data_map": f"one line for each kind of data. home: the ONE place that is right when two places differ; it must name a part from 'technologies', or be 'server disk folder /path' or 'Git repository'. Files never in the database, or say 'why_here'. kind: {', '.join(DATA_KINDS)}. copies: search index, cache, report database; 'where' also names a part from 'technologies'; each with updated_by, max_age, rebuild",
    "rules": "laws and official rules, from the industry file. source: official link or 'ask a lawyer'. [] only when there are none",
    "look": "accent: one colour like #2E6F57. feel: a few words",
    "users": "every type of person who uses it",
    "questions": f"decides: one or two of {', '.join(REQUIRED_TOPICS)}. status: open | answered | assumed. answer: full words, never just 'b'",
    "requirements": "source: user (then quote their words) | suggested. scope: in | later | out. Before STOP 2 add feature and pages (or no_page_reason)",
    "decisions": "door: one-way (hard to undo) | two-way. confirmed_by: a question id or 'plan'",
    "technologies": f"the whole stack, one line for each part. layer: {', '.join(LAYERS)}. Always name the UI framework (screens), backend (app) and database. version: the number to install, looked up (lookup_kb.py or the official site), or 'service' for something an outside company runs. supported_until: when its security fixes end, or 'no date published'. status: in-use | later (then add 'when'). proof_in_code is filled in step 3; for something outside the code write not_in_code_because",
    "stack_notes": "only when a part is not needed: {layer: why}, for example {\"database\": \"nothing is stored\"}",
    "server": "the machine for the live system. Write 'managed by provider' where there is none. Rented: price_from = a real machine of this size, its price, where you read it",
    "cost": "own server: rent is 0, but list what it still costs",
    "to_arrange": "what the user must buy, register or prepare. [] only when there is nothing",
    "flows": "one kind 'journey' and one kind 'system'. nodes have id, label, kind (person, screen, system, decision, data, external). edges have from, to, label",
    "architecture": "the deep dive: the system split into parts, each part into components (2 to 4 levels). "
    "parts: id, in (the id of the part it is inside of, or empty), name, kind (person, screen, system, job, data, external), does, tech (the exact names from technologies), requirements. "
    "For every component also: steps (what it does inside, in order), interfaces ({name, takes, gives, for}: each address, screen action, event or function others use), fails, protects, grows, code (its folder). "
    "For data: holds ({name, keeps, key}: each table, folder or cache key). "
    "links: from, to, what, how (protocol and format), wait (waits | later). Link components, not the boxes around them. "
    "paths: the most important and the most dangerous actions, {title, requirements, steps: [{from, to, what, if_fails}]}. "
    "The end-to-end picture: style {name, why, not_chosen: [{name, why_not}], split_when}. "
    "places: every device, computer, network and company, {id, in, name, kind (device, computer, cloud, network, container, company), size, open (ports and from where)}. "
    "Every part with an empty 'in', except people: tier (client, edge, app, async, data, outside, care), runs (id of a place), port, copies. "
    "later: what is added with growth, {name, tier, does, when}",
    "pages": "blocks: form, table, buttons, stats, list, text, heading, notice, code. A button with 'goto' opens another page",
    "changes": "a new fact after a yes. old_terms: words that are now wrong",
    "proofs": "kind: tests, production-start, first-use, journey, restart, restore, failure, load. proves: requirement ids",
    "waivers": "only when the user agreed to skip a kind of proof: {kind, reason, quote: their words}",
}
FIELD_GROUPS = {
    "scope": ("project", "users", "questions", "requirements"),
    "plan": ("look", "data_map", "technologies", "stack_notes", "decisions", "server", "cost", "to_arrange", "rules", "flows", "pages"),
    "build": ("technologies", "changes", "proofs", "waivers"),
}


def cmd_fields(name: str) -> int:
    parts = FIELD_GROUPS.get(name) or ((name,) if name in FIELDS else ())
    if not parts:
        print(f"Unknown part '{name}'. Choose: {', '.join([*FIELD_GROUPS, *FIELDS])}")
        return 2
    example = json.loads((SKILL_DIR / "templates" / "project.example.json").read_text(encoding="utf-8"))
    for part in parts:
        value = example.get(part)
        shown = value[:2 if part == "data_map" else 1] if isinstance(value, list) else value
        if part == "architecture":  # one whole branch: a part, its components, its data, and one action through them
            shown = {"style": value["style"], "places": value["places"], "later": value["later"][:2], "parts": [p for p in value["parts"] if p["id"] in ("phone", "app", "reserve", "expire", "db")], "links": value["links"][:3], "paths": value["paths"][:1]}
        print(f'## "{part}"{" (a list; example)" if isinstance(value, list) else ""}: {FIELDS[part]}')
        print(json.dumps(shown, ensure_ascii=False, indent=1) + "\n")
    if name == "plan":
        print("Then the deep dive into parts and components: project.py fields architecture")
    return 0


def cmd_init(root: Path) -> int:
    path = project_file(root)
    if path.exists():
        print(f"{path} already exists; not overwritten.")
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    blank = json.loads((SKILL_DIR / "templates" / "project.blank.json").read_text(encoding="utf-8"))
    blank["project"]["date"] = datetime.date.today().isoformat()
    save(root, blank)
    print(f"Created {path}\nHow to fill it: project.py fields scope")
    return 0


def cmd_approve(root: Path, gate: str, quote: str) -> int:
    data = load(root)
    if gate == "launch":
        import verify_handoff  # local import: verify_handoff imports this module

        problems = verify_handoff.verify(root, "launch")["errors"]
    else:
        problems = check_gate(root, data, gate, ready_only=True)
    if problems:
        print(f"Cannot record approval: the {gate} is not ready.")
        for p in problems:
            print(f"  - {p}")
        return 1
    if len(quote.strip()) < 2:
        print("Give the user's own words with --quote.")
        return 1
    data.setdefault("gates", {})[gate] = {
        "status": "approved",
        "quote": quote.strip(),
        "date": datetime.date.today().isoformat(),
        "fingerprint": fingerprint(data, gate),
    }
    save(root, data)
    if gate == "plan":
        import render_pack

        render_pack.render(root, data)  # the pack now says it is approved
    print(f"Recorded: {gate} approved with the words \"{quote.strip()}\"")
    return 0


def next_step(root: Path, data: dict[str, Any]) -> str:
    if check_gate(root, data, "scope", ready_only=True):
        return "Step 1 UNDERSTAND: finish the questions and the requirement list (see: fields scope), then show them and STOP."
    if approval_errors(data, "scope"):
        return "Step 1 UNDERSTAND: show the requirement list, ask for approval and STOP."
    if check_gate(root, data, "plan", ready_only=True):
        return "Step 2 PLAN: fill the plan parts in docs/project.json (see: fields plan), run check --gate plan --ready, then render. Write no other documents and no code yet."
    if approval_errors(data, "plan"):
        return "Step 2 PLAN: run render, show the plan pack, ask for approval and STOP."
    if (data.get("project") or {}).get("mode") == "plan-only":
        return "Step 2 PLAN approved: write the detailed documents (stages 4-10) and hand over. The user did not ask for a build."
    return "Steps 3-4 BUILD and PROVE: detailed documents, build by slices, then prove.py and verify_handoff.py --phase launch."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Track requirements, approvals and changes.")
    parser.add_argument("command", choices=["init", "status", "check", "approve", "render", "fields"])
    parser.add_argument("project_dir", help="the project folder (for 'fields': scope, plan, build or a part name)")
    parser.add_argument("--gate", choices=GATES)
    parser.add_argument("--ready", action="store_true", help="only check it is complete enough to show the user")
    parser.add_argument("--quote", default="", help="the user's own words of approval")
    args = parser.parse_args(argv)
    any_language_output()
    if args.command == "fields":
        return cmd_fields(args.project_dir)
    root = Path(args.project_dir).resolve()

    try:
        if args.command == "init":
            return cmd_init(root)
        data = load(root)
        if args.command == "render":
            import render_pack

            for path in render_pack.render(root, data):
                print(f"wrote {path.relative_to(root)}")
            return 0
        if args.command == "status":
            for gate in GATES:
                record = (data.get("gates") or {}).get(gate) or {}
                state = record.get("status") or "not approved"
                if state == "approved" and approval_errors(data, gate):
                    state = "OUT OF DATE: changed after the user approved it, ask again"
                print(f"{gate:7} {state}")
            print(f"Requirements in: {len(in_scope(data))}")
            print(f"Next: {next_step(root, data)}")
            return 0
        if not args.gate:
            if args.command == "approve":
                parser.error("approve needs --gate")
            args.gate = next((g for g in GATES if approval_errors(data, g)), "launch")
        if args.command == "approve":
            return cmd_approve(root, args.gate, args.quote)
        problems = check_gate(root, data, args.gate, args.ready)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if problems:
        print(f"STOP: {args.gate} {'is not ready to show' if args.ready else 'gate is closed'}")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK: {args.gate} {'is ready to show the user' if args.ready else 'gate is open'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
