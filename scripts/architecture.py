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
# The whole system in one picture: where each part stands in it, and what it runs on.
TIERS = {"client": "Devices", "edge": "Way in", "app": "Application", "async": "Background work", "data": "Data", "outside": "Outside services", "care": "Keeps it running"}
PLACES = {"device": "Device of a person", "computer": "Own computer", "cloud": "Rented server or cloud", "network": "Private network", "container": "Container", "company": "Run by another company"}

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


def top_parts(data: dict[str, Any]) -> list[dict[str, Any]]:
    return [p for p in section(data, "parts") if not text(p.get("in"))]


def roots(data: dict[str, Any], key: str = "parts") -> dict[str, str]:
    """For every part (or place): the outermost one it is inside of."""
    parents = {text(p.get("id")): text(p.get("in")) for p in section(data, key)}
    return {pid: above(parents, pid)[-1] for pid in parents if pid}


def whole_errors(data: dict[str, Any]) -> list[str]:
    """The end-to-end picture: style, places, tiers, and what comes later."""
    found: list[str] = []
    a = data.get("architecture") or {}
    style = a.get("style") if isinstance(a.get("style"), dict) else {}
    places, later, tops = section(data, "places"), section(data, "later"), top_parts(data)
    for field, meaning in (("name", "for example 'Modular monolith with a background worker'"), ("why", "the number or request that decides it"), ("split_when", "the measured sign that it is time to change")):
        if not text(style.get(field)):
            found.append(f"architecture.style: '{field}' is empty ({meaning})")
    if sum(bool(text(o.get("name")) and text(o.get("why_not"))) for o in items(style, "not_chosen")) < 2:
        found.append("architecture.style: 'not_chosen' needs at least 2 other styles, each with name and why_not")

    parents = {text(p.get("id")): text(p.get("in")) for p in places}
    used = {text(p.get("runs")) for p in section(data, "parts")}
    if not places:
        found.append("architecture.places: name every device, computer, network and company the parts run on")
    elif len(parents) < len(places):
        found.append("architecture.places: two places have the same id")
    for p in places:
        pid, up, kind = text(p.get("id")), text(p.get("in")), text(p.get("kind"))
        say = f"architecture place '{pid or text(p.get('name')) or '?'}'"
        if not pid or not text(p.get("name")):
            found.append(f"{say}: 'id' or 'name' is empty")
            continue
        if kind not in PLACES:
            found.append(f"{say}: 'kind' must be one of {', '.join(PLACES)}")
        if up and up not in parents:
            found.append(f"{say}: it is inside '{up}', which does not exist")
        elif parents.get(above(parents, pid)[-1]) in parents:
            found.append(f"{say}: it is inside itself")
        if kind in ("computer", "cloud") and not text(p.get("open")):
            found.append(f"{say}: 'open' is empty (which ports can be reached and from where, or 'nothing')")
        if not any(pid in above(parents, u) for u in used):
            found.append(f"{say}: nothing runs there")

    filled = {text(x.get("tier")) for x in later}
    if any(text(p.get("kind")) == "job" for p in section(data, "parts")):
        filled.add("async")  # a job inside the application is background work too
    for p in tops:
        say, tier = f"architecture part '{text(p.get('id'))}'", text(p.get("tier"))
        if text(p.get("kind")) == "person":
            continue
        filled.add(tier)
        if tier not in TIERS:
            found.append(f"{say}: 'tier' must be one of {', '.join(TIERS)}")
        if text(p.get("runs")) not in parents:
            found.append(f"{say}: 'runs' must be the id of a place")
        if tier in ("edge", "app", "data") and not text(p.get("port")):
            found.append(f"{say}: 'port' is empty (the port it listens on, or 'none')")
    for x in later:
        if text(x.get("tier")) not in TIERS or not all(text(x.get(k)) for k in ("name", "does", "when")):
            found.append(f"architecture.later '{text(x.get('name')) or '?'}': needs name, tier, does, and when (something you can measure)")
    if not later:
        found.append("architecture.later: name what is added first when many more people use it, and the number that tells you")
    for tier in ("edge", "app", "async", "data"):
        if tier not in filled:
            found.append(f"architecture: nothing stands in '{tier}' ({TIERS[tier]}). Write in 'later' what would come there and when")

    if "microservice" in text(style.get("name")).lower():
        services, root = {text(p.get("id")) for p in tops if text(p.get("tier")) == "app"}, roots(data)
        if len(services) < 2:
            found.append("architecture.style: microservices need at least 2 parts in tier 'app'")
        for p in tops:
            # a message broker (tier async) is there to be shared; a store is not
            users = {root.get(text(k.get("from"))) for k in section(data, "links") if root.get(text(k.get("to"))) == text(p.get("id"))} & services
            if text(p.get("tier")) == "data" and len(users) > 1 and not text(p.get("shared")):
                found.append(f"architecture part '{text(p.get('id'))}': {len(users)} services use the same store. Give each its own, or say in 'shared' why not")
    return found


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
    if tracker.new_enough(data, (2, 4)) or section(data, "places"):
        found += whole_errors(data)
    return found


# ---------------------------------------------------------------- the paper


def picture(data: dict[str, Any]) -> list[str]:
    """The whole system as one Mermaid drawing: places as frames, one box for each part, the protocols on the lines."""
    places, tops, root = section(data, "places"), top_parts(data), roots(data)
    number = {text(p.get("id")): f"p{n}" for n, p in enumerate(tops)}
    place = {text(p.get("id")): f"z{n}" for n, p in enumerate(places)}
    safe = lambda v: text(v).replace('"', "'").replace("<", "&lt;").replace(">", "&gt;")  # noqa: E731
    shape = {"person": ('(["', '"])'), "data": ('[("', '")]')}

    def box(p: dict[str, Any]) -> str:
        left, right = shape.get(text(p.get("kind")), ('["', '"]'))
        port = text(p.get("port"))
        facts = [f"<b>{safe(p.get('name'))}</b>", safe(p.get("tech")), f"port {safe(port)}" if port and port.lower() != "none" else ""]
        return f"{number[text(p.get('id'))]}{left}{'<br>'.join(f for f in facts if f)}{right}"

    out = ["```mermaid", "flowchart LR"]

    def frame(up: str, depth: int) -> None:
        for z in places:
            zid = text(z.get("id"))
            if text(z.get("in")) != up or depth > 5:
                continue
            pad = "  " * depth
            out.append(f'{pad}subgraph {place[zid]}["{safe(z.get("name"))}"]')
            out.extend(f"{pad}  {box(p)}" for p in tops if text(p.get("runs")) == zid)
            frame(zid, depth + 1)
            out.append(f"{pad}end")

    frame("", 1)
    out += [f"  {box(p)}" for p in tops if text(p.get("runs")) not in place]
    joined: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for k in section(data, "links"):
        a, b = root.get(text(k.get("from")), ""), root.get(text(k.get("to")), "")
        if a in number and b in number and a != b:
            joined.setdefault((a, b), []).append(k)
    for (a, b), ks in joined.items():
        ways = list(dict.fromkeys(safe(k.get("how")).split(",")[0].strip() for k in ks))
        arrow = "-.->" if all(text(k.get("wait")) == "later" for k in ks) else "-->"
        out.append(f'  {number[a]} {arrow}|"{" + ".join(ways[:2])}"| {number[b]}')
    return [*out, "```"]


def whole(data: dict[str, Any]) -> list[str]:
    """Style, drawing, places and growth: the first chapter of the paper."""
    from render_pack import table

    a = data.get("architecture") or {}
    style = a.get("style") if isinstance(a.get("style"), dict) else {}
    places, tops = section(data, "places"), top_parts(data)
    if not places:
        return []
    names = {text(p.get("id")): text(p.get("name")) for p in places}
    out = ["## 1. The whole system", "", f"**{text(style.get('name'))}.** {text(style.get('why'))}", "", *picture(data), "", "A dotted line does not wait for the answer.", ""]
    out += table(["Part", "Stands in", "Built with", "Runs on", "Port", "Copies"], [[p.get("name"), TIERS.get(text(p.get("tier"))), p.get("tech"), names.get(text(p.get("runs"))), p.get("port"), p.get("copies") or "1"] for p in tops if text(p.get("kind")) != "person"])
    out += ["", *table(["Place", "What it is", "Inside", "Size", "Can be reached"], [[p.get("name"), PLACES.get(text(p.get("kind"))), names.get(text(p.get("in"))), p.get("size"), p.get("open")] for p in places])]
    out += ["", "**Styles we did not choose**", "", *table(["Style", "Why not"], [[o.get("name"), o.get("why_not")] for o in items(style, "not_chosen")]), "", f"**Time to change it:** {text(style.get('split_when'))}"]
    out += ["", "**Comes later, only when needed**", "", *table(["What", "Where", "What it does", "When"], [[x.get("name"), TIERS.get(text(x.get("tier"))), x.get("does"), x.get("when")] for x in section(data, "later")]), ""]
    return out


def document(data: dict[str, Any]) -> str:
    from render_pack import table  # local import: render_pack imports this module

    parts, links, paths = (section(data, k) for k in ("parts", "links", "paths"))
    names = {text(p.get("id")): text(p.get("name")) for p in parts}
    out = ["# The system from the inside", "", "Made from `architecture` in `docs/project.json`. Change it there, not here.", "",
           "The whole system comes first, then what is inside each part, then what happens step by step.", ""]

    def tree(up: str, depth: int) -> None:
        for p in parts:
            if text(p.get("in")) == up and depth < 9:
                out.append(f"{'  ' * depth}- **{text(p.get('name'))}** ({KINDS.get(text(p.get('kind')), '?')}{', ' + text(p.get('tech')) if text(p.get('tech')) else ''}): {text(p.get('does'))}")
                tree(text(p.get("id")), depth + 1)

    first = whole(data)
    out += [*first, f"## {1 + bool(first)}. All parts", ""]
    tree("", 0)
    out += ["", f"## {2 + bool(first)}. Who talks to whom", ""]
    out += table(["From", "To", "What", "How", "The sender"], [[names.get(text(k.get("from"))), names.get(text(k.get("to"))), k.get("what"), k.get("how"), WAITS.get(text(k.get("wait")))] for k in links])
    out += ["", f"## {3 + bool(first)}. Each part", ""]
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
    out += [f"## {4 + bool(first)}. Step by step", ""]
    for path in paths:
        out += [f"### {text(path.get('title'))}", ""]
        out += table(["", "From", "To", "What happens", "If it fails"], [[n, names.get(text(s.get("from"))), names.get(text(s.get("to"))), s.get("what"), s.get("if_fails")] for n, s in enumerate(items(path, "steps"), 1)])
        out.append("")
    return "\n".join(out).rstrip() + "\n"
