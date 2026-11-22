#!/usr/bin/env python3
"""Repository checks to run before committing.

Usage: python3 tools/check_repo.py

1. Relative Markdown links point to existing files, and anchors to existing headings.
2. Source keys cited in the syntheses exist in 1-state-of-the-art/sources.md, with the
   evidence level they declare ("[key1, key2 — A/B]").
3. Every registry key is cited somewhere, and registry rows are sorted by key.
Exit code 1 if any check fails.
"""
import glob
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOA = os.path.join(ROOT, "1-state-of-the-art")
SKIP_DIRS = {".git", "node_modules", "sandbox", "reviews", "notes"}


def slug(heading):
    """GitHub heading anchor, simplified."""
    h = re.sub(r"[`*_]", "", heading.strip().lower())
    h = "".join(c for c in h if c.isalnum() or c in " -" or unicodedata.category(c).startswith("L"))
    return h.replace(" ", "-")


def anchors(path):
    found, counts, in_code = set(), {}, False
    for line in open(path, encoding="utf-8"):
        if line.startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            s = slug(m.group(2))
            n = counts.get(s, 0)
            found.add(s if n == 0 else f"{s}-{n}")
            counts[s] = n + 1
    return found


def check_links():
    problems = []
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            text = re.sub(r"```.*?```", "", open(path, encoding="utf-8").read(), flags=re.S)
            for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
                target = m.group(1)
                if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = os.path.normpath(os.path.join(dirpath, file_part)) if file_part else path
                rel = os.path.relpath(path, ROOT)
                if not os.path.exists(dest):
                    problems.append(f"{rel}: missing {target}")
                elif anchor and dest.endswith(".md") and anchor not in anchors(dest):
                    problems.append(f"{rel}: bad anchor {target}")
    return problems


def registry():
    rows = []
    for line in open(os.path.join(SOA, "sources.md"), encoding="utf-8"):
        if line.startswith("| ") and not line.startswith("| Key"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append((cells[0], cells[-1]))
    return rows


def check_sources():
    rows = registry()
    levels = dict(rows)
    problems, cited = [], set()
    keys = [k for k, _ in rows]
    if keys != sorted(keys):
        problems.append("sources.md: rows not sorted by key")
    synthesis_patterns = ("a*.md", "rq[0-9]*.md", "security.md")
    files = sorted(
        path for pattern in synthesis_patterns
        for path in glob.glob(os.path.join(SOA, pattern))
    )
    files.extend(os.path.join(SOA, name) for name in ("README.md", "models.md", "tools.md"))
    for path in files:
        name = os.path.basename(path)
        for m in re.finditer(r"\[([^\[\]]+)\](?!\()", open(path, encoding="utf-8").read()):
            inner = m.group(1)
            if not re.search(r"[a-z]-[a-z0-9]|—", inner) and inner.strip() not in levels:
                continue
            for seg in inner.split(";"):
                if "—" in seg:
                    keys_part, declared_part = seg.rsplit("—", 1)
                    declared = set(re.findall(r"\b[ABCD]\b", declared_part))
                else:
                    keys_part, declared = seg, None
                found = set()
                for k in (k.strip() for k in keys_part.split(",") if k.strip()):
                    token = k.split()[0]
                    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", token):
                        continue
                    if token in levels:
                        cited.add(token)
                        found.add(levels[token])
                    else:
                        problems.append(f"{name}: unknown source key '{token}'")
                if declared and found and declared != found:
                    problems.append(f"{name}: declares {'/'.join(sorted(declared))}, registry says "
                                    f"{'/'.join(sorted(found))} in [{seg.strip()[:80]}]")
    for key in sorted(set(levels) - cited):
        problems.append(f"sources.md: '{key}' is cited in no synthesis")
    return problems


def main():
    failed = False
    for title, problems in (("links", check_links()), ("sources", check_sources())):
        print(f"{title}: {len(problems)} problem(s)")
        for p in problems:
            print(f"  {p}")
        failed |= bool(problems)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
