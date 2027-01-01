"""The deep dive: the system split into parts, each part into its components.

Reads "architecture" in docs/project.json. project.py uses errors() to check it,
render_pack.py uses document() to write docs/00-ARCHITECTURE.md.
"""
from __future__ import annotations

from typing import Any

import project as tracker

KINDS = {"person": "Person", "screen": "Screen", "system": "Software", "job": "Runs by itself", "data": "Stored data", "external": "Outside service"}
WAITS = {"waits": "waits for the answer", "later": "does not wait"}
# Parts of the stack that must be found again in the deep dive. Hosting, backup and tools are not inside the program.
RUNNING = ("screens", "app", "database", "cache", "files", "login", "web", "services")
MAX_DEPTH = 4

text, items = tracker.text, tracker.items


def section(data: dict[str, Any], key: str) -> list[dict[str, Any]]:
    a = data.get("architecture")
    return items(a, key) if isinstance(a, dict) else []


def above(parents: dict[str, str], pid: str) -> list[str]:
    """The part itself and everything it is inside of, from the inside out."""
    chain = []
    while pid and pid not in chain:
        chain.append(pid)
        pid = parents.get(pid, "")
    return chain


def related(parents: dict[str, str], a: str, b: str) -> bool:
    return a in above(parents, b) or b in above(parents, a)


def errors(data: dict[str, Any]) -> list[str]:
    parts, links, paths = (section(data, k) for k in ("parts", "links", "paths"))
    if not parts:
        return ["architecture: split the system into its parts and components (project.py fields architecture)"]
    found: list[str] = []
    ids = [text(p.get("id")) for p in parts]
    parents = {text(p.get("id")): text(p.get("in")) for p in parts}
    inside = {pid: [p for p in parts if text(p.get("in")) == pid] for pid in ids}
    say = lambda p: f"architecture part '{text(p.get('id')) or text(p.get('name')) or '?'}'"  # noqa: E731

    for pid in sorted({i for i in ids if ids.count(i) > 1}):
        found.append(f"architecture: two parts have the id '{pid}'")
    for p in parts:
        pid, up, kind = text(p.get("id")), text(p.get("in")), text(p.get("kind"))
        if not pid:
            found.append(f"{say(p)}: 'id' is empty")
        for field in ("name", "does"):
            if not text(p.get(field)):
                found.append(f"{say(p)}: '{field}' is empty")
        if kind not in KINDS:
            found.append(f"{say(p)}: 'kind' must be one of {', '.join(KINDS)}")
        if up and up not in parents:
            found.append(f"{say(p)}: it is inside '{up}', which does not exist")
        chain = above(parents, pid)
        if up and parents.get(chain[-1]):
            found.append(f"{say(p)}: it is inside itself")
        elif len(chain) > MAX_DEPTH:
            found.append(f"{say(p)}: more than {MAX_DEPTH} levels deep; make it flatter")
        if kind in ("system", "screen", "job", "data") and not up and not text(p.get("tech")):
            found.append(f"{say(p)}: 'tech' is empty (the names from technologies)")
        if inside.get(pid):
            if len(inside[pid]) == 1:
                found.append(f"{say(p)}: only one component inside; name the others, or put it all in one part")
            continue
        if kind == "system" and not up and not text(p.get("whole")):
            found.append(f"{say(p)}: look inside it. Name its components, or say in 'whole' why there is nothing to split")
        if kind in ("system", "job", "external") and not text(p.get("fails")):
            found.append(f"{say(p)}: 'fails' is empty (what happens, and what the person sees, when it does not work)")
        if kind in ("system", "job") and not tracker.words(p.get("steps")):
            found.append(f"{say(p)}: 'steps' is empty (what it does inside, in order)")
        if kind == "data" and not items(p, "holds"):
            found.append(f"{say(p)}: 'holds' is empty (its tables, collections, folders or keys)")
        for h in items(p, "holds"):
            if not text(h.get("name")) or not text(h.get("keeps")):
                found.append(f"{say(p)}: every line in 'holds' needs 'name' and 'keeps'")
                break

    joined: set[str] = set()
    for n, link in enumerate(links, 1):
        a, b = text(link.get("from")), text(link.get("to"))
        label = f"architecture link {n} ({a} to {b})"
        unknown = [end for end in (a, b) if end not in parents]
        if unknown:
            found.append(f"{label}: part '{unknown[0]}' does not exist")
            continue
        if related(parents, a, b):
            found.append(f"{label}: one is inside the other; link the components")
        for field, meaning in (("what", "what goes across"), ("how", "the way, for example 'HTTPS, JSON' or 'SQL' or 'same program'")):
            if not text(link.get(field)):
                found.append(f"{label}: '{field}' is empty ({meaning})")
        if text(link.get("wait")) not in WAITS:
            found.append(f"{label}: 'wait' must be 'waits' or 'later'")
        joined |= {a, b}
    for p in parts:
        pid = text(p.get("id"))
        if pid in parents and not inside[pid] and pid not in joined:
            found.append(f"{say(p)}: nothing is connected to it")

    if not paths:
        found.append("architecture.paths: show at least one important action, step by step through the components")
    for path in paths:
        title, steps = text(path.get("title")) or "?", items(path, "steps")
        if len(steps) < 3:
            found.append(f"architecture path '{title}': needs at least 3 steps")
        if not any(text(s.get("if_fails")) for s in steps):
            found.append(f"architecture path '{title}': say at one step or more what happens 'if_fails'")
        for n, s in enumerate(steps, 1):
            a, b = text(s.get("from")), text(s.get("to"))
            if a not in parents or b not in parents:
                found.append(f"architecture path '{title}', step {n}: part '{b if a in parents else a}' does not exist")
            elif not text(s.get("what")):
                found.append(f"architecture path '{title}', step {n}: 'what' is empty")
            elif a != b and not any(
                (related(parents, a, x) and related(parents, b, y)) or (related(parents, a, y) and related(parents, b, x))
                for x, y in ((text(k.get("from")), text(k.get("to"))) for k in links)
            ):
                found.append(f"architecture path '{title}', step {n}: no link joins '{a}' and '{b}'")

    covered = {text(x) for p in parts for x in tracker.words(p.get("requirements"))}
    known = {text(r.get("id")) for r in items(data, "requirements")}
    for r in tracker.in_scope(data):
        if text(r.get("id")) not in covered:
            found.append(f"architecture: no part is responsible for {text(r.get('id'))} ({text(r.get('text'))[:60]})")
    for wrong in sorted(covered - known):
        found.append(f"architecture: a part names {wrong}, which is not a requirement")
    written = " | ".join(f"{text(p.get('tech'))} {text(p.get('name'))}" for p in parts).lower()
    for t in tracker.tech_in_use(data):
        if text(t.get("layer")) in RUNNING and text(t.get("name")).lower() not in written:
            found.append(f"architecture: '{text(t.get('name'))}' is in the tech stack, but no part's 'tech' names it")
    return found


# ---------------------------------------------------------------- the paper


def document(data: dict[str, Any]) -> str:
    from render_pack import table  # local import: render_pack imports this module

    parts, links, paths = (section(data, k) for k in ("parts", "links", "paths"))
    names = {text(p.get("id")): text(p.get("name")) for p in parts}
    out = ["# The system from the inside", "", "Made from `architecture` in `docs/project.json`. Change it there, not here.", "",
           "The big parts come first, then what is inside each of them, then what happens step by step.", ""]

    def tree(up: str, depth: int) -> None:
        for p in parts:
            if text(p.get("in")) == up and depth < 9:
                out.append(f"{'  ' * depth}- **{text(p.get('name'))}** ({KINDS.get(text(p.get('kind')), '?')}{', ' + text(p.get('tech')) if text(p.get('tech')) else ''}): {text(p.get('does'))}")
                tree(text(p.get("id")), depth + 1)

    out += ["## 1. All parts", ""]
    tree("", 0)
    out += ["", "## 2. Who talks to whom", ""]
    out += table(["From", "To", "What", "How", "The sender"], [[names.get(text(k.get("from"))), names.get(text(k.get("to"))), k.get("what"), k.get("how"), WAITS.get(text(k.get("wait")))] for k in links])
    out += ["", "## 3. Each part", ""]
    for p in parts:
        facts = [(label, text(p.get(key))) for key, label in (("tech", "Built with"), ("code", "Code"), ("fails", "When it fails"), ("protects", "Protection"), ("grows", "When there are more users"), ("whole", "Not split, because"))]
        out += [f"### {text(p.get('name'))}", "", text(p.get("does")), ""]
        out += [f"- **{label}:** {value}" for label, value in facts if value]
        if p.get("requirements"):
            out.append(f"- **Requests:** {', '.join(tracker.words(p['requirements']))}")
        if p.get("steps"):
            out += ["", *[f"{n}. {text(s)}" for n, s in enumerate(tracker.words(p["steps"]), 1)]]
        if items(p, "interfaces"):
            out += ["", *table(["Way in", "Takes", "Gives back", "For"], [[i.get(k) for k in ("name", "takes", "gives", "for")] for i in items(p, "interfaces")])]
        if items(p, "holds"):
            out += ["", *table(["Holds", "What is kept", "Key and indexes"], [[h.get(k) for k in ("name", "keeps", "key")] for h in items(p, "holds")])]
        out.append("")
    out += ["## 4. Step by step", ""]
    for path in paths:
        out += [f"### {text(path.get('title'))}", ""]
        out += table(["", "From", "To", "What happens", "If it fails"], [[n, names.get(text(s.get("from"))), names.get(text(s.get("to"))), s.get("what"), s.get("if_fails")] for n, s in enumerate(items(path, "steps"), 1)])
        out.append("")
    return "\n".join(out).rstrip() + "\n"
