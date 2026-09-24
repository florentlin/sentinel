"""Summarise captures: is AGENTS.md in the main request, and which gabarit skills are listed?

Usage: python3 summary.py GABARIT_DIR CAPTURE.jsonl...
A skill counts as listed when the start of its description is in the request.
"""
import json
import os
import re
import sys


def skills(gabarit):
    found = {}
    root = os.path.join(gabarit, ".agents", "skills")
    for name in sorted(os.listdir(root)):
        text = open(os.path.join(root, name, "SKILL.md"), encoding="utf-8").read()
        m = re.search(r"^description:\s*(.+)$", text, re.M)
        found[name] = m.group(1).strip()[:60] if m else name
    return found


def main():
    gabarit, captures = sys.argv[1], sys.argv[2:]
    lines = open(os.path.join(gabarit, "AGENTS.md"), encoding="utf-8").read().splitlines()
    marker = max(lines, key=len)[:60]
    expected = skills(gabarit)
    print("| Capture | Requêtes | AGENTS.md | Skills | Requête principale (Ko) |")
    print("|---|---|---|---|---|")
    for path in captures:
        posts = [json.loads(l) for l in open(path) if l.strip()]
        posts = [r for r in posts if r.get("method") == "POST"]
        if not posts:
            print(f"| {os.path.basename(path)} | 0 | — | — | — |")
            continue
        main_req = max(posts, key=lambda r: len(json.dumps(r["body"])))
        text = json.dumps(main_req["body"], ensure_ascii=False).replace("\\n", "\n")
        listed = [n for n, d in expected.items() if d in text]
        agents = "oui" if marker in text else "non"
        size = len(json.dumps(main_req["body"], ensure_ascii=False)) // 1000
        print(f"| {os.path.basename(path)[:-6]} | {len(posts)} | {agents} | {len(listed)}/{len(expected)} | {size} |")


if __name__ == "__main__":
    main()
