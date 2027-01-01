#!/usr/bin/env python3
"""
Plan-pack generator (zero dependencies).
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Turns docs/project.json into what a non-technical person needs to decide:
  docs/00-PLAN-PACK.md         one plain-language summary
  docs/00-REQUIREMENTS.md      tick list: request -> feature -> page -> test -> result
  docs/00-flow-<n>-<kind>.svg  connected flowchart images
  docs/00-preview.html         clickable pages + flowcharts + summary in one file

Run through: project.py render <project_dir>
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from typing import Any

import architecture
import project as tracker
import prove

BOX_W, LINE_H, GAP_X, GAP_Y, PAD = 190, 18, 36, 66, 30
KINDS = {  # kind: (fill, border, legend)
    "person": ("#E6F0FF", "#2F6FDE", "Person"),
    "screen": ("#EAF7EE", "#2E8B57", "Screen or step"),
    "system": ("#FFFFFF", "#4A5568", "Software part"),
    "decision": ("#FFF6DD", "#B7791F", "Question"),
    "data": ("#F3ECFF", "#7A4FD0", "Stored data"),
    "external": ("#F2F4F7", "#8A94A6", "Outside service"),
}


def esc(value: Any) -> str:
    return html.escape(tracker.text(value), quote=True)


def wrap(label: str, width: int = 24) -> list[str]:
    lines: list[str] = []
    for word in label.split():
        if lines and len(lines[-1]) + 1 + len(word) <= width:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines or [""]


# ---------------------------------------------------------------- flowchart


def _layers(ids: list[str], edges: list[tuple[str, str]]) -> tuple[dict[str, int], set[tuple[str, str]]]:
    """Longest-path layers; arrows that go back up (loops) are found first."""
    out: dict[str, list[str]] = {i: [] for i in ids}
    for a, b in edges:
        out[a].append(b)
    state: dict[str, int] = {}
    back: set[tuple[str, str]] = set()

    def visit(start: str) -> None:
        stack = [(start, iter(out[start]))]
        state[start] = 1
        while stack:
            node, children = stack[-1]
            child = next(children, None)
            if child is None:
                state[node] = 2
                stack.pop()
            elif state.get(child) == 1:
                back.add((node, child))
            elif child not in state:
                state[child] = 1
                stack.append((child, iter(out[child])))

    targets = {b for _, b in edges}
    for i in [i for i in ids if i not in targets] + ids:
        if i not in state:
            visit(i)
    layer = {i: 0 for i in ids}
    for _ in ids:
        for a, b in edges:
            if (a, b) not in back and a != b:
                layer[b] = max(layer[b], layer[a] + 1)
    return layer, back


def flow_svg(flow: dict[str, Any]) -> str:
    nodes = {tracker.text(n.get("id")): n for n in tracker.items(flow, "nodes")}
    ids = list(nodes)
    if not ids:
        return '<svg xmlns="http://www.w3.org/2000/svg" width="520" height="60"><text x="20" y="35" font-size="14">This flowchart has no boxes yet.</text></svg>'
    raw = [e for e in tracker.items(flow, "edges") if tracker.text(e.get("from")) in nodes and tracker.text(e.get("to")) in nodes]
    pairs = list(dict.fromkeys((tracker.text(e["from"]), tracker.text(e["to"])) for e in raw))
    layer, back = _layers(ids, pairs)

    # Long arrows pass through invisible points so they do not cross boxes.
    rows: dict[int, list[str]] = {}
    for i in ids:
        rows.setdefault(layer[i], []).append(i)
    route: dict[tuple[str, str], list[str]] = {}
    links: list[tuple[str, str]] = []
    for a, b in pairs:
        if a == b:
            continue
        top, low = (b, a) if (a, b) in back else (a, b)
        chain = [top]
        for depth in range(layer[top] + 1, layer[low]):
            ghost = f"~{a}~{b}~{depth}"
            rows.setdefault(depth, []).append(ghost)
            chain.append(ghost)
        chain.append(low)
        links += list(zip(chain, chain[1:]))
        route[(a, b)] = chain[::-1] if (a, b) in back else chain

    order = sorted(rows)
    for sweep in range(8):  # reduce crossings: sort by average neighbour position
        down = sweep % 2 == 0
        for depth in order if down else order[::-1]:
            ref = rows.get(depth - 1 if down else depth + 1, [])
            place = {n: k / max(1, len(ref)) for k, n in enumerate(ref)}
            current = {n: k / max(1, len(rows[depth])) for k, n in enumerate(rows[depth])}

            def key(n: str) -> float:
                near = [place[a if b == n else b] for a, b in links if n in (a, b) and (a if b == n else b) in place]
                return sum(near) / len(near) if near else current[n]

            rows[depth].sort(key=key)

    label = {i: wrap(tracker.text(nodes[i].get("label"))) for i in ids}
    width_of = lambda n: 24 if n.startswith("~") else BOX_W
    row_h = {d: max([24 + LINE_H * len(label[n]) for n in rows[d] if n in label] or [24]) for d in order}
    row_w = {d: sum(width_of(n) for n in rows[d]) + GAP_X * (len(rows[d]) - 1) for d in order}
    width = max(max(row_w.values()), 520) + 2 * PAD
    pos: dict[str, tuple[float, float, float]] = {}
    y = PAD + 34
    for d in order:
        x = (width - row_w[d]) / 2
        for n in rows[d]:
            pos[n] = (x + width_of(n) / 2, y, row_h[d])
            x += width_of(n) + GAP_X
        y += row_h[d] + GAP_Y
    height = y - GAP_Y + PAD + 34

    title = esc(flow.get("title"))
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" role="img" aria-label="{title}" font-family="system-ui,Segoe UI,Arial,sans-serif">',
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5A6577"/></marker></defs>',
        f'<rect width="{width:.0f}" height="{height:.0f}" fill="#FCFCFD"/>',
        f'<text x="{width / 2:.0f}" y="{PAD}" text-anchor="middle" font-size="17" font-weight="600" fill="#1A202C">{title}</text>',
    ]
    texts = []
    for (a, b), chain in route.items():
        up = (a, b) in back
        pts: list[tuple[float, float]] = []
        for n in chain:
            x, top, h = pos[n]
            if n == chain[0]:
                pts.append((x + (24 if up else 0), top if up else top + h))
            elif n == chain[-1]:
                pts.append((x + (24 if up else 0), top + h if up else top))
            else:
                pts += [(x, top + h), (x, top)] if up else [(x, top), (x, top + h)]
        path = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            bend = (y2 - y1) / 2
            path += f"L{x2:.1f} {y2:.1f}" if abs(x1 - x2) < 1 else f"C{x1:.1f} {y1 + bend:.1f} {x2:.1f} {y2 - bend:.1f} {x2:.1f} {y2:.1f}"
        dash = ' stroke-dasharray="5 4"' if up else ""
        svg.append(f'<path d="{path}" fill="none" stroke="#5A6577" stroke-width="1.5"{dash} marker-end="url(#arrow)"/>')
        words = next((tracker.text(e.get("label")) for e in raw if (tracker.text(e["from"]), tracker.text(e["to"])) == (a, b) and tracker.text(e.get("label"))), "")
        if words:
            lx, ly = (pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2
            w = len(words) * 6.6 + 12
            texts.append(f'<rect x="{lx - w / 2:.1f}" y="{ly - 10:.1f}" width="{w:.1f}" height="19" rx="4" fill="#FCFCFD"/><text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="middle" font-size="12" fill="#3B4656">{esc(words)}</text>')
    for i in ids:
        x, top, h = pos[i]
        fill, line, _ = KINDS.get(tracker.text(nodes[i].get("kind")), KINDS["system"])
        radius = 22 if nodes[i].get("kind") in ("person", "decision") else 7
        svg.append(f'<rect x="{x - BOX_W / 2:.1f}" y="{top:.1f}" width="{BOX_W}" height="{h}" rx="{radius}" fill="{fill}" stroke="{line}" stroke-width="1.5"/>')
        first = top + h / 2 - LINE_H * (len(label[i]) - 1) / 2 + 5
        for k, line_text in enumerate(label[i]):
            svg.append(f'<text x="{x:.1f}" y="{first + k * LINE_H:.1f}" text-anchor="middle" font-size="13.5" fill="#1A202C">{esc(line_text)}</text>')
    svg += texts
    lx = float(PAD)
    for kind in [k for k in KINDS if any(tracker.text(n.get("kind")) == k for n in nodes.values())]:
        fill, line, words = KINDS[kind]
        svg.append(f'<rect x="{lx:.0f}" y="{height - 28:.0f}" width="13" height="13" rx="3" fill="{fill}" stroke="{line}"/><text x="{lx + 18:.0f}" y="{height - 17:.0f}" font-size="11.5" fill="#3B4656">{words}</text>')
        lx += 30 + len(words) * 6.4
    svg.append("</svg>")
    return "\n".join(svg)


# ---------------------------------------------------------------- markdown


def cell(value: Any) -> str:
    return tracker.text(value).replace("|", "/").replace("\n", " ") or "-"


def table(head: list[str], rows: list[list[Any]]) -> list[str]:
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]


def money(data: dict[str, Any], key: str) -> str:
    cost = data.get("cost") or {}
    value = tracker.text(cost.get(key))
    return f"{tracker.text(cost.get('currency'))} {value}".strip() if value else "-"


def size(value: Any, unit: str) -> str:
    """'8' -> '8 GB', but 'managed by provider' stays as it is."""
    shown = tracker.text(value)
    return f"{shown} {unit}" if re.fullmatch(r"[\d.,]+", shown) else shown or "-"


def notes_to_check(data: dict[str, Any]) -> list[tuple[str, str]]:
    found = [("We assumed", tracker.text(q.get("answer"))) for q in tracker.items(data, "questions") if q.get("status") == "assumed"]
    for d in tracker.items(data, "decisions"):
        if d.get("door") == "one-way":
            found.append(("Hard to change later", f"{tracker.text(d.get('pick'))}. {tracker.text(d.get('why'))}. Other option: {tracker.text(d.get('runner_up'))}."))
    return found


ARRANGE_HEAD = ["What", "Why", "Who", "How long it takes", "Cost"]


def arrange_rows(data: dict[str, Any]) -> list[list[Any]]:
    return [[a.get(k) for k in ("what", "why", "who", "time", "cost")] for a in tracker.items(data, "to_arrange")]


DATA_HEAD = ["Information", "Kept in", "How much", "Kept for", "Safety copy"]
RULE_HEAD = ["Rule", "Why it applies", "What we do", "Source"]


def data_rows(data: dict[str, Any]) -> list[list[Any]]:
    return [[d.get(k) for k in ("what", "home", "size", "keep", "backup")] for d in tracker.items(data, "data_map")]


def rule_rows(data: dict[str, Any]) -> list[list[Any]]:
    return [[r.get(k) for k in ("rule", "why", "we_do", "source")] for r in tracker.items(data, "rules")]


def flow_names(data: dict[str, Any]) -> list[str]:
    return [f"00-flow-{n}-{re.sub(r'[^A-Za-z0-9_-]+', '-', tracker.text(f.get('kind'))) or 'flow'}.svg" for n, f in enumerate(tracker.items(data, "flows"), 1)]


STACK_HEAD = ["Part", "What", "Version", "Security fixes until", "Its job here", "Why this one", "Free or paid", "Cost per month"]


def stack_rows(data: dict[str, Any]) -> list[list[Any]]:
    order = list(tracker.LAYERS)
    rows = sorted(tracker.tech_in_use(data), key=lambda t: order.index(t.get("layer")) if t.get("layer") in order else len(order))
    return [[tracker.LAYERS.get(tracker.text(t.get("layer")), ""), *(t.get(k) for k in ("name", "version", "supported_until", "job", "why", "kind", "monthly_cost"))] for t in rows]


def plan_pack_md(data: dict[str, Any]) -> str:
    project, server, cost = data.get("project") or {}, data.get("server") or {}, data.get("cost") or {}
    reqs = tracker.items(data, "requirements")
    out = [f"# {tracker.text(project.get('name'))}: the plan in simple words", "", tracker.text(project.get("one_line")), ""]
    out += ["## 1. Who uses it", ""] + [f"- **{tracker.text(u.get('name'))}** ({tracker.text(u.get('device')) or 'any device'}): {tracker.text(u.get('does'))}" for u in tracker.items(data, "users")]
    out += ["", "## 2. What you get, and what you do not", ""]
    for scope, title in (("in", "In the first version"), ("later", "Later"), ("out", "Not included")):
        chosen = [r for r in reqs if r.get("scope") == scope]
        if chosen:
            out.append(f"**{title}**")
            out += [f"- {tracker.text(r.get('id'))}: {tracker.text(r.get('text'))}" + (" *(our suggestion, you did not ask for this)*" if r.get("source") == "suggested" else "") for r in chosen]
            out.append("")
    out += ["## 3. Technology we will use", ""]
    out += table(STACK_HEAD, stack_rows(data))
    later = [tracker.text(t.get("name")) + (f" ({tracker.text(t.get('when'))})" if tracker.text(t.get("when")) else "") for t in tracker.items(data, "technologies") if t.get("status") == "later"]
    if later:
        out += ["", "Only if you grow: " + "; ".join(later)]
    if tracker.items(data, "data_map"):
        out += ["", "**Your information and where it is kept**", ""]
        out += table(DATA_HEAD, data_rows(data))
        copies = [f"- {tracker.text(d.get('what'))}: also copied to {tracker.text(c.get('where'))}, at most {tracker.text(c.get('max_age'))} behind" for d in tracker.items(data, "data_map") for c in tracker.items(d, "copies")]
        out += [""] + copies if copies else []
    out += ["", "## 4. Server and cost", ""]
    out += table(["Item", "Value"], [
        ["Where it runs", tracker.text(server.get("where")) + (" (you already have it)" if server.get("already_owned") else "")],
        ["Processor (vCPU)", server.get("vcpu")], ["Memory (RAM)", size(server.get("ram_gb"), "GB")],
        ["Disk", size(server.get("disk_gb"), "GB")], ["System", server.get("os")],
        ["Monthly cost", f"{money(data, 'monthly_low')} to {money(data, 'monthly_high')}"], ["One-time cost", money(data, "one_time")],
        ["Based on", f"{tracker.text(cost.get('assumptions'))} (prices checked {tracker.text(cost.get('price_date'))})"]])
    if tracker.text(server.get("price_from")):
        out += ["", f"Server price taken from: {tracker.text(server.get('price_from'))}"]
    if tracker.text(server.get("notes")):
        out += ["", tracker.text(server.get("notes"))]
    out += ["", "## 5. How it works", ""]
    for name, flow in zip(flow_names(data), tracker.items(data, "flows")):
        out += [f"![{tracker.text(flow.get('title'))}](./{name})", ""]
    big = [p for p in architecture.section(data, "parts") if not tracker.text(p.get("in"))]
    if big:
        style = data["architecture"].get("style")
        if isinstance(style, dict) and tracker.text(style.get("name")):
            out += [f"**Architecture: {tracker.text(style.get('name'))}.** {tracker.text(style.get('why'))}", "", "The whole system in one drawing is at the start of [00-ARCHITECTURE.md](./00-ARCHITECTURE.md).", ""]
        out += ["The parts of the system. What is inside each one, and every step: [00-ARCHITECTURE.md](./00-ARCHITECTURE.md).", ""]
        out += table(["Part", "What it does", "Built with", "Inside"], [[p.get("name"), p.get("does"), p.get("tech"), ", ".join(tracker.text(c.get("name")) for c in architecture.section(data, "parts") if tracker.text(c.get("in")) == tracker.text(p.get("id")))] for p in big])
        out.append("")
    if tracker.items(data, "pages"):
        out += ["## 6. Screens", "", "Open [00-preview.html](./00-preview.html) in a browser to click through them.", ""]
        out += table(["Screen", "Who", "What it is for", "Covers"], [[p.get("name"), p.get("user"), p.get("purpose"), ", ".join(tracker.text(r.get("id")) for r in tracker.in_scope(data) if p.get("id") in (r.get("pages") or []))] for p in tracker.items(data, "pages")])
    out += ["", "## 7. What you need to arrange", ""]
    out += table(ARRANGE_HEAD, arrange_rows(data)) if arrange_rows(data) else ["Nothing to buy or register."]
    if tracker.items(data, "rules"):
        out += ["", "**Rules that apply** (this is guidance; ask a lawyer or auditor before launch)", ""]
        out += table(RULE_HEAD, rule_rows(data))
    out += ["", "## 8. Please check before we build", ""]
    out += [f"- **{title}:** {words}" for title, words in notes_to_check(data)]
    gate = (data.get("gates") or {}).get("plan") or {}
    if gate.get("status") == "approved":
        out += ["", f"You approved this plan on {tracker.text(gate.get('date'))}: \"{tracker.text(gate.get('quote'))}\""]
    else:
        out += ["- Is anything missing, wrong, or not needed?", "", "Nothing is built until you say yes to this plan."]
    return "\n".join(out) + "\n"


def proof_ids(data: dict[str, Any], requirement: dict[str, Any]) -> list[str]:
    rid = requirement.get("id")
    named = list(requirement.get("proof") or [])
    return named + [p["id"] for p in tracker.items(data, "proofs") if rid in (p.get("proves") or []) and p.get("id") not in named]


def requirements_md(root: Path, data: dict[str, Any]) -> str:
    done, now = prove.results(root), prove.source_fingerprint(root)
    rows = []
    for r in tracker.items(data, "requirements"):
        ids = proof_ids(data, r)
        if r.get("scope") != "in":
            status = {"later": "Later", "out": "Not included"}.get(tracker.text(r.get("scope")), "-")
        elif ids and all(prove.problem(root, data, i, done, now) is None for i in ids):
            status = "Passed"
        elif any(i in done and not done[i].get("passed") for i in ids):
            status = "FAILED"
        elif any(i in done for i in ids):
            status = "Out of date, test again"
        else:
            status = "Not tested yet"
        said = f"\"{tracker.text(r.get('quote'))}\"" if r.get("source") == "user" else "our suggestion"
        rows.append([r.get("id"), r.get("text"), said, r.get("feature"), ", ".join(r.get("pages") or []), ", ".join(ids), status])
    lines = ["# Requirement tick list", "", "Made from `docs/project.json` and the recorded test runs in `docs/proof/`. Do not edit by hand.", ""]
    lines += table(["ID", "What you asked for", "Your words", "How it is met", "Screens", "Tests", "Result"], rows)
    changes = tracker.items(data, "changes")
    if changes:
        lines += ["", "## Changes since the start", ""] + table(["ID", "Date", "What changed", "Documents updated"], [[c.get("id"), c.get("date"), c.get("fact"), ", ".join(c.get("updated") or [])] for c in changes])
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- clickable preview

CSS = """
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,Segoe UI,Arial,sans-serif;color:#1A202C;background:#EEF1F5}
.bar{background:#1F2A3D;color:#fff;padding:10px 20px;display:flex;gap:6px 18px;align-items:center;flex-wrap:wrap}
.bar b{font-size:16px}.bar span{color:#C6CFDD;font-size:13px}
.tabs{display:flex;gap:4px;margin-left:auto}.tabs button{background:none;border:0;color:#DCE3EE;padding:7px 12px;border-radius:6px;font:inherit;cursor:pointer}
.tabs button.on{background:#fff;color:#1F2A3D}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #7FB0FF;outline-offset:2px}
.tab{display:none}.tab.on{display:block}.screens{display:none;grid-template-columns:230px 1fr;gap:20px;padding:20px;max-width:1240px;margin:auto}.screens.on{display:grid}
nav h3{font-size:12px;color:#5A6577;margin:14px 0 4px;font-weight:600}nav h3:first-child{margin-top:0}
nav button{display:block;width:100%;text-align:left;background:none;border:0;border-radius:6px;padding:8px 10px;font:inherit;cursor:pointer;color:inherit}nav button:hover{background:#E0E6EF}nav button.on{background:#2F6FDE;color:#fff}
.page{display:none}.page.on{display:block}.frame{background:#fff;border:1px solid #D5DBE5;border-radius:10px;padding:22px;overflow:hidden}
.frame.phone{max-width:390px;border-radius:26px;border-width:8px;border-color:#2B3445;padding:20px 16px}
.why{color:#5A6577;font-size:13.5px;margin:0 0 10px}h1{font-size:21px;margin:0 0 14px;line-height:1.25}h2{font-size:17px;margin:20px 0 8px}
label{display:block;margin:0 0 12px;font-size:13.5px;color:#3B4656}input,select,textarea{display:block;width:100%;margin-top:4px;padding:9px 10px;border:1px solid #BAC4D3;border-radius:6px;font:inherit;background:#fff;color:#1A202C}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.btn{background:#2F6FDE;color:#fff;border:1px solid #2F6FDE;border-radius:6px;padding:9px 16px;font:inherit;cursor:pointer}.btn+.btn{background:#fff;color:#2456B3}
.scroll{overflow-x:auto;margin:10px 0}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid #E3E8EF;vertical-align:top}th{font-size:12.5px;color:#5A6577}
.stats{display:flex;flex-wrap:wrap;gap:10px 30px;margin:10px 0 16px}.stats div{font-size:13px;color:#5A6577}.stats b{display:block;font-size:26px;color:#1A202C;font-variant-numeric:tabular-nums;line-height:1.2}
.notice{background:#FFF6DD;border:1px solid #EBD79B;border-radius:6px;padding:10px 12px;margin:10px 0}.code{width:150px;height:150px;border:2px dashed #8A94A6;border-radius:8px;display:grid;place-items:center;text-align:center;color:#5A6577;font-size:13px;margin:10px auto}
.doc{max-width:1000px;margin:20px auto;background:#fff;border:1px solid #D5DBE5;border-radius:10px;padding:24px;overflow-x:auto}.doc h1:not(:first-child){margin-top:32px}.doc svg{max-width:100%;height:auto;display:block;margin:0 auto 26px}
#toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#1F2A3D;color:#fff;padding:10px 16px;border-radius:8px;display:none}
@media(max-width:760px){.screens.on{display:block;padding:12px}nav{margin-bottom:14px}.tabs{margin-left:0}.frame.phone{max-width:none}}
"""

SIZES = '<button type="button" data-size="phone">Phone size</button><button type="button" data-size="desktop">Desktop size</button>'

JS = """
const q=s=>[...document.querySelectorAll(s)];let timer;
function tab(id){q('.tab').forEach(e=>e.classList.toggle('on',e.id===id));q('[data-tab]').forEach(b=>b.classList.toggle('on',b.dataset.tab===id))}
function page(id){if(!document.getElementById('p-'+id))return;q('.page').forEach(e=>e.classList.toggle('on',e.id==='p-'+id));q('nav button').forEach(b=>b.classList.toggle('on',b.dataset.page===id));tab('screens');location.hash=id;scrollTo(0,0)}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.size){q('.frame').forEach(f=>{f.classList.toggle('phone',b.dataset.size==='phone')});q('[data-size]').forEach(x=>x.classList.toggle('on',x===b))}else if(b.dataset.tab)tab(b.dataset.tab);else if(b.dataset.page)page(b.dataset.page);else if(b.classList.contains('btn')){const t=document.getElementById('toast');t.style.display='block';clearTimeout(timer);timer=setTimeout(()=>t.style.display='none',2200)}});
addEventListener('hashchange',()=>page(location.hash.slice(1)));if(location.hash)page(location.hash.slice(1));
"""


def _buttons(buttons: list[dict[str, Any]]) -> str:
    made = []
    for b in buttons:
        goto = f' data-page="{esc(b.get("goto"))}"' if tracker.text(b.get("goto")) else ""
        made.append(f'<button type="button" class="btn"{goto}>{esc(b.get("label"))}</button>')
    return f'<div class="btns">{"".join(made)}</div>' if made else ""


def _block(block: dict[str, Any]) -> str:
    kind = block.get("type")
    buttons = _buttons(tracker.items(block, "buttons"))
    if kind == "form":
        fields = []
        for f in tracker.items(block, "fields"):
            options = f.get("options")
            if isinstance(options, list) and options:
                control = "<select>" + "".join(f"<option>{esc(o)}</option>" for o in options) + "</select>"
            else:
                control = f'<input value="{esc(f.get("value"))}">'
            fields.append(f"<label>{esc(f.get('label'))}{control}</label>")
        return "".join(fields) + buttons
    if kind == "table":
        head = "".join(f"<th>{esc(c)}</th>" for c in tracker.words(block.get("columns")))
        body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in (block.get("rows") if isinstance(block.get("rows"), list) else []) if isinstance(row, list))
        return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>{buttons}'
    if kind == "stats":
        return '<div class="stats">' + "".join(f"<div><b>{esc(i.get('value'))}</b>{esc(i.get('label'))}</div>" for i in tracker.items(block, "items")) + "</div>"
    if kind == "list":
        return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in tracker.words(block.get("items"))) + "</ul>"
    if kind in ("notice", "code"):
        return f'<div class="{kind}">{esc(block.get("text"))}</div>{buttons}'
    if kind == "heading":
        return f"<h2>{esc(block.get('text'))}</h2>"
    return (f"<p>{esc(block.get('text'))}</p>" if tracker.text(block.get("text")) else "") + buttons


def _html_table(head: list[str], rows: list[list[Any]]) -> str:
    return '<div class="scroll"><table><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"


def accent_css(data: dict[str, Any]) -> str:
    """The project's own colour, with white text only where it stays readable."""
    accent = tracker.text((data.get("look") or {}).get("accent"))
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", accent):
        return ""
    parts = [int(accent[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    light = sum(w * (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4) for w, c in zip((0.2126, 0.7152, 0.0722), parts))
    ink = "#fff" if 1.05 / (light + 0.05) >= 4.5 else "#1A202C"
    return f"nav button.on,.btn{{background:{accent};border-color:{accent};color:{ink}}}.btn+.btn{{background:#fff;color:#1A202C;border-color:#BAC4D3}}"


def preview_html(data: dict[str, Any]) -> str:
    project, server = data.get("project") or {}, data.get("server") or {}
    pages = tracker.items(data, "pages")
    nav, body, people = [], [], []
    for p in pages:
        if tracker.text(p.get("user")) not in people:
            people.append(tracker.text(p.get("user")))
    for person in people:
        nav.append(f"<h3>{esc(person)}</h3>")
        nav += [f'<button type="button" data-page="{esc(p.get("id"))}"{" class=on" if p is pages[0] else ""}>{esc(p.get("name"))}</button>' for p in pages if tracker.text(p.get("user")) == person]
    for p in pages:
        covers = ", ".join(tracker.text(r.get("id")) for r in tracker.in_scope(data) if p.get("id") in (r.get("pages") or []))
        body.append(
            f'<section class="page{" on" if p is pages[0] else ""}" id="p-{esc(p.get("id"))}"><p class="why">{esc(p.get("purpose"))}{". Covers " + esc(covers) if covers else ""}</p>'
            f'<div class="frame {"phone" if p.get("device") == "phone" else "desktop"}"><h1>{esc(p.get("name"))}</h1>{"".join(_block(b) for b in tracker.items(p, "blocks"))}</div></section>')
    flows = "".join(flow_svg(f).replace('id="arrow"', f'id="arrow{n}"').replace("url(#arrow)", f"url(#arrow{n})") for n, f in enumerate(tracker.items(data, "flows")))
    words = {"in": "First version", "later": "Later", "out": "Not included"}
    plan = "<h1>What you get</h1>" + _html_table(["ID", "Request", "When", "Whose idea"], [[r.get("id"), r.get("text"), words.get(tracker.text(r.get("scope"))), "You asked" if r.get("source") == "user" else "Our suggestion"] for r in tracker.items(data, "requirements")])
    plan += "<h1>Technology</h1>" + _html_table(STACK_HEAD, stack_rows(data))
    if data_rows(data):
        plan += "<h1>Your information and where it is kept</h1>" + _html_table(DATA_HEAD, data_rows(data))
    plan += "<h1>Server and cost</h1>" + _html_table(["Item", "Value"], [["Where it runs", server.get("where")], ["Size", ", ".join(dict.fromkeys((size(server.get("vcpu"), "vCPU"), size(server.get("ram_gb"), "GB memory"), size(server.get("disk_gb"), "GB disk"))))], ["System", server.get("os")], ["Monthly", f"{money(data, 'monthly_low')} to {money(data, 'monthly_high')}"], ["One time", money(data, "one_time")]])
    later = [[t.get("name"), t.get("when")] for t in tracker.items(data, "technologies") if t.get("status") == "later"]
    plan += "<h1>Only if you grow</h1>" + _html_table(["What", "When"], later) if later else ""
    plan += "<h1>What you need to arrange</h1>" + _html_table(ARRANGE_HEAD, arrange_rows(data)) if arrange_rows(data) else ""
    if rule_rows(data):
        plan += "<h1>Rules that apply (guidance; ask a lawyer)</h1>" + _html_table(RULE_HEAD, rule_rows(data))
    plan += "<h1>Please check</h1>" + _html_table(["Note", "Detail"], [list(n) for n in notes_to_check(data)]) if notes_to_check(data) else ""
    first = "screens" if pages else "flows"
    tab_button = lambda name, words_: f'<button type="button" data-tab="{name}"{" class=on" if name == first else ""}>{words_}</button>'
    return (
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(project.get("name"))}: preview</title><style>{CSS}{accent_css(data)}</style></head><body>'
        f'<div class="bar"><b>{esc(project.get("name"))}</b><span>Preview with sample data. Nothing is saved.</span><div class="tabs">{SIZES if pages else ""}{tab_button("screens", "Screens") if pages else ""}{tab_button("flows", "How it works")}{tab_button("plan", "Plan")}</div></div>'
        + (f'<div class="tab screens on" id="screens"><nav aria-label="Screens">{"".join(nav)}</nav><main>{"".join(body)}</main></div>' if pages else "")
        + f'<div class="tab{" on" if first == "flows" else ""}" id="flows"><div class="doc">{flows}</div></div><div class="tab" id="plan"><div class="doc">{plan}</div></div>'
        f'<div id="toast" role="status">In the real app this button will work. This is only a preview.</div><script>{JS}</script></body></html>\n')


def outputs(root: Path, data: dict[str, Any]) -> dict[str, str]:
    files = {"00-PLAN-PACK.md": plan_pack_md(data), "00-REQUIREMENTS.md": requirements_md(root, data), "00-preview.html": preview_html(data)}
    if architecture.section(data, "parts"):
        files["00-ARCHITECTURE.md"] = architecture.document(data)
    for name, flow in zip(flow_names(data), tracker.items(data, "flows")):
        files[name] = flow_svg(flow) + "\n"
    return files


def render(root: Path, data: dict[str, Any]) -> list[Path]:
    docs = root / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    files = outputs(root, data)
    for old in docs.glob("00-flow-*.svg"):
        if old.name not in files:
            old.unlink()
    for name, body in files.items():
        (docs / name).write_text(body, encoding="utf-8")
    return [docs / name for name in files]
