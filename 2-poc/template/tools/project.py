#!/usr/bin/env python3
"""Views and deterministic checks for the project/ knowledge base (Sentinel model v0).

Usage:
  project.py view [--role R] [--topic T] [--date YYYY-MM-DD]
  project.py log --since YYYY-MM-DD
  project.py check
  project.py to-review

Requires PyYAML (`pip install pyyaml`, or `uv run --with pyyaml tools/project.py ...`).
"""

import argparse
import datetime as dt
import re
import signal
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing: pip install pyyaml (or uv run --with pyyaml tools/project.py ...)")

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "project"
STATUSES = {"proposed", "validated", "contested", "superseded", "abandoned"}
ACTIVE = {"proposed", "validated", "contested"}
FIELDS = ("id", "statement", "topic", "status", "valid_from", "source", "author", "authority")
COVERS = re.compile(r"Covers\s*:\s*((?:A-\d+[\s,]*)+)")
LOG_LINE = re.compile(r"^- (\d{4}-\d{2}-\d{2})\b")


def load(name):
    path = PROJECT / name
    if not path.exists():
        return []
    return yaml.safe_load(path.read_text(encoding="utf-8")) or []


def date(value):
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value))


def active_at(assertions, day=None):
    """Active assertions; with a date, the state valid in the world at that date."""
    if day is None:
        return [a for a in assertions if a.get("status") in ACTIVE]
    known = [a for a in assertions if date(a["valid_from"]) <= day]
    superseded = {r for a in known for r in a.get("supersedes") or []}
    return [a for a in known if a["id"] not in superseded and a.get("status") != "abandoned"]


def open_at(question, day=None):
    if day is None:
        return question.get("status") == "open"
    if not question.get("opened_on") or date(question["opened_on"]) > day:
        return False
    return not question.get("closed_on") or date(question["closed_on"]) > day


def view(args):
    assertions = load("assertions.yaml")
    day = date(args.date) if args.date else None
    chosen = [
        a for a in active_at(assertions, day)
        if (not args.role or not a.get("roles") or args.role in a["roles"])
        and (not args.topic or a.get("topic") == args.topic)
    ]
    title = f"View {args.role or 'all roles'}" + (f" on {day}" if day else "")
    print(f"# {title}\n")
    for topic in sorted({a["topic"] for a in chosen}):
        print(f"## {topic}")
        for a in sorted((a for a in chosen if a["topic"] == topic), key=lambda a: a["id"]):
            mark = {"proposed": " (proposed)", "contested": " (CONTESTED)"}.get(a["status"], "")
            print(f"- [{a['id']}] {a['statement']}{mark} — authority {a['authority']}, since {a['valid_from']}")
        print()
    questions = [
        q for q in load("questions.yaml")
        if open_at(q, day)
        and (not args.role or not q.get("roles") or args.role in q["roles"])
        and (not args.topic or q.get("topic") == args.topic)
    ]
    if questions:
        print("## Open questions")
        for q in questions:
            print(f"- [{q['id']}] {q['title']} ({', '.join(q.get('assertions') or [])})")


def log(args):
    since = date(args.since)
    path = PROJECT / "log.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        m = LOG_LINE.match(line)
        if m and date(m.group(1)) >= since:
            print(line)


def check(_args):
    errors, warnings = [], []
    assertions = load("assertions.yaml")
    by_id = {}
    for a in assertions:
        missing = [f for f in FIELDS if a.get(f) in (None, "")]
        if missing:
            errors.append(f"{a.get('id', '?')}: missing fields {missing}")
            continue
        if a["id"] in by_id:
            errors.append(f"{a['id']}: duplicate id")
        by_id[a["id"]] = a
        if a["status"] not in STATUSES:
            errors.append(f"{a['id']}: unknown status \"{a['status']}\"")
        if not isinstance(a["authority"], int) or not 1 <= a["authority"] <= 7:
            errors.append(f"{a['id']}: authority outside 1–7")
        try:
            date(a["valid_from"])
        except ValueError:
            errors.append(f"{a['id']}: invalid date")
        file = str(a["source"]).split("#")[0]
        if not (PROJECT / file).exists():
            warnings.append(f"{a['id']}: source not found ({file})")

    successors = {}
    for a in by_id.values():
        for r in a.get("supersedes") or []:
            old = by_id.get(r)
            if old is None:
                errors.append(f"{a['id']} supersedes {r}, which does not exist")
                continue
            successors[r] = a["id"]
            if old["status"] not in {"superseded", "abandoned"}:
                errors.append(f"{r} is superseded by {a['id']} but has status \"{old['status']}\"")
            if date(a["valid_from"]) < date(old["valid_from"]) or a["authority"] > old["authority"]:
                errors.append(
                    f"{a['id']} supersedes {r} without being more recent and of at least equal authority "
                    f"({a['valid_from']}/{a['authority']} vs {old['valid_from']}/{old['authority']})"
                )
    for a in by_id.values():
        if a["status"] == "superseded" and a["id"] not in successors:
            warnings.append(f"{a['id']} is superseded without a successor")

    question_ids = set()
    for q in load("questions.yaml"):
        if q.get("id") in question_ids:
            errors.append(f"{q.get('id')}: duplicate question")
        question_ids.add(q.get("id"))
        for r in q.get("assertions") or []:
            if r not in by_id:
                errors.append(f"{q.get('id')} cites {r}, which does not exist")
        if q.get("status") == "closed" and not q.get("decision"):
            warnings.append(f"{q.get('id')} closed without a linked decision")

    for line in errors:
        print(f"ERROR    {line}")
    for line in warnings:
        print(f"WARNING  {line}")
    print(f"{len(by_id)} assertions, {len(question_ids)} questions: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


def to_review(_args):
    by_id = {a["id"]: a for a in load("assertions.yaml")}
    successors = {r: a["id"] for a in by_id.values() for r in a.get("supersedes") or []}
    found = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".txt", ".feature", ".py", ".ts", ".js"}:
            continue
        parts = path.relative_to(ROOT).parts
        if parts[0] in {"project", "node_modules", "AGENTS.md", "CLAUDE.md"} or any(p.startswith(".") for p in parts):
            continue
        for num, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            for block in COVERS.findall(line):
                for ident in re.findall(r"A-\d+", block):
                    a = by_id.get(ident)
                    if a and a["status"] in {"superseded", "abandoned"}:
                        found += 1
                        successor = successors.get(ident, "none")
                        print(f"{path.relative_to(ROOT)}:{num} cites {ident} ({a['status']}, superseded by {successor})")
    if not found:
        print("No deliverable to review.")


def main():
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("view")
    p.add_argument("--role")
    p.add_argument("--topic")
    p.add_argument("--date")
    p.set_defaults(func=view)
    p = commands.add_parser("log")
    p.add_argument("--since", required=True)
    p.set_defaults(func=log)
    commands.add_parser("check").set_defaults(func=check)
    commands.add_parser("to-review").set_defaults(func=to_review)
    args = parser.parse_args()
    sys.exit(args.func(args) or 0)


if __name__ == "__main__":
    main()
