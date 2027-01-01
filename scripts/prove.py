#!/usr/bin/env python3
"""
Proof runner (zero dependencies).
Part of the principal-architect Agent Skill.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).

Runs the commands listed under "proofs" in docs/project.json and records what
really happened: exit code, time, output, and a fingerprint of the source code.
A claim such as "tested" counts only when it is recorded here.

  prove.py <project_dir>               run every proof
  prove.py <project_dir> --only T1 T3  run some of them

If this machine cannot run a proof (for example no Docker), copy the project to
one that can, with prove.py and project.py beside it, run it there with --only,
and bring docs/proof/ back. It counts while the source code is the same.

It runs commands from docs/project.json on this machine. Read them first when
the project came from someone else. Never point them at live customer data.
"""

from __future__ import annotations

import argparse
import datetime
import fnmatch
import hashlib
import json
import os
import platform
import re
import signal
import subprocess
import sys
from pathlib import Path
from typing import Any

import project as tracker

KINDS = {
    "tests": "the automatic tests pass",
    "production-start": "the system starts from nothing with its real (production) settings",
    "first-use": "on an empty system the first administrator can be created and can log in",
    "journey": "one complete real-life journey works from start to end",
    "restart": "data is still there after a restart",
    "restore": "a backup can be restored into an empty system",
    "failure": "when something fails (offline, expired login, refused request) the user is told and nothing is lost",
    "load": "it holds twice the expected busiest load",
}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".next", ".nuxt", ".cache", ".pytest_cache", ".idea", ".vscode"}
SKIP_AT_TOP = {"docs", "dist", "build", "out", "target", "coverage", "tmp", "data", "backups", "logs"}  # src/data/ is code, data/ is not
SKIP_SUFFIXES = {".md", ".log", ".pyc", ".sqlite", ".sqlite3", ".db", ".tsbuildinfo"}
FAKE_RE = re.compile(r"^\s*(true|:|exit\s+0|echo\b.*|printf\b.*|sleep\s+\S+|cat\b.*|ls\b.*|pwd|date)?\s*$", re.DOTALL)


def is_fake(command: str) -> bool:
    """True when no part of the command tests anything."""
    return all(FAKE_RE.match(part) for part in re.split(r"&&|\|\||[;&|\n]", command))


def ignored_by_git(root: Path) -> list[str]:
    """Simple patterns from the top .gitignore: files that are not part of the product."""
    path = root / ".gitignore"
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines() if path.is_file() else []
    if any(line.startswith("!") for line in lines):
        return []  # exceptions need real git rules, so look at everything
    return [line.strip().rstrip("/") for line in lines if line.strip().strip("/*") and not line.startswith("#")]


def source_files(root: Path) -> list[Path]:
    found, patterns = [], ignored_by_git(root)

    def ignored(path: Path) -> bool:
        rel = path.relative_to(root).as_posix()
        return any(fnmatch.fnmatch(rel, p.lstrip("/")) if "/" in p else fnmatch.fnmatch(path.name, p) for p in patterns)

    for folder, dirs, names in os.walk(root):
        here = Path(folder)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not (here == root and d in SKIP_AT_TOP) and not (here / d / "pyvenv.cfg").is_file() and not ignored(here / d))
        for name in sorted(names):
            path = here / name
            if path.suffix.lower() in SKIP_SUFFIXES or name == ".env" or path.is_symlink() or ignored(path):
                continue
            found.append(path)
    return found


def source_fingerprint(root: Path) -> str:
    digest = hashlib.sha256()
    for path in source_files(root):
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).digest())  # the same on Windows and Linux
    return digest.hexdigest()[:16]


def results(root: Path) -> dict[str, dict[str, Any]]:
    try:
        stored = json.loads((root / "docs" / "proof" / "results.json").read_text(encoding="utf-8"))["results"]
        return {r["id"]: r for r in stored}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def problem(root: Path, data: dict[str, Any], pid: str, done: dict[str, dict[str, Any]], now: str) -> str | None:
    """Why a recorded run does not count, or None when it does."""
    listed = next((p for p in tracker.items(data, "proofs") if tracker.text(p.get("id")) == pid), None)
    r = done.get(pid)
    if listed is None:
        return "is not in the proofs list"
    if is_fake(tracker.text(listed.get("command"))):
        return "does not test anything"
    if not r:
        return "was never run (use prove.py)"
    if not r.get("passed"):
        return f"failed (see {r.get('log')})"
    if r.get("command") != tracker.text(listed.get("command")):
        return "was changed after it ran; run it again"
    if r.get("source") != now:
        return "ran on older code; run it again"
    if not r.get("output_bytes"):
        return "printed nothing, so nobody can see what it checked"
    log = root / "docs" / "proof" / f"{safe_name(pid)}.log"
    if not log.is_file() or hashlib.sha256(log.read_bytes()).hexdigest() != r.get("log_sha256"):
        return "has no matching output file; run it again with prove.py"
    return None


def safe_name(pid: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]", "_", pid)


def stop_process(process: subprocess.Popen) -> None:
    """Stop the command and everything it started."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True, check=False)
        process.kill()
    else:
        os.killpg(process.pid, signal.SIGKILL)


def run_one(root: Path, proof: dict[str, Any], log_dir: Path) -> dict[str, Any]:
    pid, command = tracker.text(proof.get("id")), tracker.text(proof.get("command"))
    started = datetime.datetime.now(datetime.timezone.utc)
    timed_out = False
    process = subprocess.Popen(command, shell=True, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        output, _ = process.communicate(timeout=float(tracker.number(proof.get("timeout_seconds"), 600)))
    except subprocess.TimeoutExpired:
        timed_out = True
        stop_process(process)
        output, _ = process.communicate()
    log = log_dir / f"{safe_name(pid)}.log"
    log.write_bytes(f"$ {command}\n".encode() + output[-200_000:])
    return {
        "id": pid,
        "kind": proof.get("kind"),
        "what": proof.get("what"),
        "command": command,
        "passed": process.returncode == 0 and not timed_out,
        "exit_code": process.returncode,
        "timed_out": timed_out,
        "seconds": round((datetime.datetime.now(datetime.timezone.utc) - started).total_seconds(), 1),
        "ran_at": started.isoformat(timespec="seconds"),
        "machine": platform.node(),
        "output_bytes": len(output),
        "log": f"docs/proof/{log.name}",
        "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run and record the proofs in docs/project.json.")
    parser.add_argument("project_dir")
    parser.add_argument("--only", nargs="*", default=[], help="proof ids to run")
    args = parser.parse_args(argv)
    root = Path(args.project_dir).resolve()
    tracker.any_language_output()
    try:
        data = tracker.load(root)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    proofs = [p for p in tracker.items(data, "proofs") if not args.only or p.get("id") in args.only]
    if not proofs:
        print("No proofs to run. Add them under 'proofs' in docs/project.json. Kinds:")
        for kind, meaning in KINDS.items():
            print(f"  {kind:17} {meaning}")
        return 2

    log_dir = root / "docs" / "proof"
    log_dir.mkdir(parents=True, exist_ok=True)
    path = log_dir / "results.json"
    kept = results(root)
    for proof in proofs:
        pid = tracker.text(proof.get("id"))
        if is_fake(tracker.text(proof.get("command"))):
            print(f"{pid}: REFUSED, '{tracker.text(proof.get('command'))}' does not test anything")
            kept.pop(pid, None)
            continue
        before = source_fingerprint(root)
        result = run_one(root, proof, log_dir)
        result["source"] = source_fingerprint(root)
        if result["source"] != before:
            result["note"] = "the command changed source files while running"
        kept[pid] = result
        print(f"{pid}: {'passed' if result['passed'] else 'FAILED'} ({result['seconds']}s) {tracker.text(proof.get('what'))}  log: {result['log']}")
    known = {tracker.text(p.get("id")) for p in tracker.items(data, "proofs")}
    record = {"made_by": "scripts/prove.py", "results": [r for i, r in kept.items() if i in known]}
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return 0 if all(kept.get(tracker.text(p.get("id")), {}).get("passed") for p in proofs) else 1


if __name__ == "__main__":
    raise SystemExit(main())
