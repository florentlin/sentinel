"""Stage 2b of the independent rebuild: compare our framing and state of the art with two rebuilds.

Each comparator runs in its own folder outside the repository, holding three sides: `ours/` (the repository
at a tag: 0-framing, 1-state-of-the-art without notes, decisions) and the two rebuilds, shown as `rebuild-a/`
and `rebuild-b/` so that the comparator does not know which model wrote which. A second pass re-checks every
verdict. A script checks that each side's items appear in the coverage sections.

Usage:
  python tools/compare_rebuilds.py --a <rebuild box> --b <rebuild box> --cli claude|codex --out <dir> [--tag framing-2026-11-12]
"""
import argparse
import io
import json
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rebuild as rb  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
DEFAULTS = {"claude": ("claude-fable-5-2", "max"), "codex": ("gpt-6.1-sol", "max")}
DELIVERABLES = ["brief.md", "framing.md", "sota", "sources.md", "decisions.md", "search-log.md"]

COMPARE = """Three sides worked toward the same goal, stated in `rebuild-a/brief.md`:
- `ours/`: a research repository. Framing in `ours/0-framing/`, state of the art in `ours/1-state-of-the-art/`, decisions in `ours/decisions/`.
- `rebuild-a/` and `rebuild-b/`: two independent rebuilds, each from that brief, up to a state of the art.

Compare them to find where `ours` should change. Read every file you need; use web search or fetch to settle disputed facts. Do not read folders outside this one.

Write `comparison.md`, in English, with these sections:

1. `## Coverage: ours`, `## Coverage: rebuild-a`, `## Coverage: rebuild-b`: one line per research question, decision, synthesis axis and hypothesis of that side, by its ID (for `ours`: RQ1 to RQ7, D1 to D7, A1 to A9; for the rebuilds: their RQn and Hn), with its counterpart in the other two sides or "absent".
2. `## Differences`: a table `| # | Topic | ours | rebuild-a | rebuild-b | Evidence | Verdict | Action for ours |`. Evidence cites files and, where needed, the sources they cite. Verdict: "ours better", "rebuild-a better", "rebuild-b better", "equivalent" or "unclear", with one sentence of reason.
3. `## Sources missing from ours`: sources found by a rebuild and absent from `ours/1-state-of-the-art/sources.md` that bear on a finding of ours, with the finding.
4. `## Summary`: the five changes to `ours` with the strongest evidence.

Be specific; do not praise. End with a short message."""

RECHECK = """Second pass. Re-check every verdict of the Differences table against the files and sources it cites. Change any verdict or action the evidence does not support, add any difference you missed, and complete any coverage line missing an item. Add the line "Re-checked: yes" at the end of `comparison.md`. End with a short message."""


def export_ours(tag, dest):
    """Copy 0-framing, 1-state-of-the-art (without notes) and decisions from a tag."""
    data = subprocess.run(["git", "archive", "--format=tar", tag, "0-framing", "1-state-of-the-art", "decisions"],
                          cwd=REPO, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        members = [m for m in tar.getmembers() if not re.search(r"/notes(/|$)", m.name)]
        tar.extractall(dest, members=members, filter="data")


def prepare(out, a_box, b_box, tag):
    if out.exists():
        return
    out.mkdir(parents=True)
    export_ours(tag, out / "ours")
    for side, box in (("rebuild-a", a_box), ("rebuild-b", b_box)):
        for item in DELIVERABLES:
            src = box / item
            if src.is_dir():
                shutil.copytree(src, out / side / item)
            elif src.exists():
                (out / side).mkdir(exist_ok=True)
                shutil.copy2(src, out / side / item)


def coverage_gaps(out, a_box, b_box):
    path = out / "comparison.md"
    if not path.exists():
        return ["`comparison.md` is missing."]
    text = path.read_text(encoding="utf-8")
    sections = {m.group(1): m.end() for m in re.finditer(r"^## Coverage: (ours|rebuild-a|rebuild-b)\s*$", text, re.M)}
    gaps = []
    expected = {"ours": [f"RQ{i}" for i in range(1, 8)] + [f"D{i}" for i in range(1, 8)] + [f"A{i}" for i in range(1, 10)]}
    for side, box in (("rebuild-a", a_box), ("rebuild-b", b_box)):
        framing = (box / "framing.md").read_text(encoding="utf-8") if (box / "framing.md").exists() else ""
        readme = (box / "sota" / "README.md").read_text(encoding="utf-8") if (box / "sota" / "README.md").exists() else ""
        rqs = sorted(set(re.findall(r"\bRQ\d+\b", framing)), key=lambda s: int(s[2:]))
        hs = sorted({m.group(1) for m in re.finditer(r"^\W*(H\d+)\b", readme, re.M)}, key=lambda s: int(s[1:]))
        expected[side] = rqs + hs
    for side, ids in expected.items():
        if side not in sections:
            gaps.append(f"Section `## Coverage: {side}` is missing.")
            continue
        start = sections[side]
        nxt = re.search(r"^## ", text[start:], re.M)
        body = text[start:start + nxt.start()] if nxt else text[start:]
        missing = [i for i in ids if not re.search(rf"\b{i}\b", body)]
        if missing:
            gaps.append(f"`## Coverage: {side}` lacks: {', '.join(missing)}.")
    if not re.search(r"^## Differences", text, re.M) or text.count("\n|") < 5:
        gaps.append("`## Differences` is missing or nearly empty.")
    return gaps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="rebuild shown as rebuild-a")
    ap.add_argument("--b", required=True, help="rebuild shown as rebuild-b")
    ap.add_argument("--cli", choices=["claude", "codex"], required=True)
    ap.add_argument("--out", required=True, help="comparison folder, outside the repository")
    ap.add_argument("--tag", default="framing-2026-11-12")
    ap.add_argument("--model")
    ap.add_argument("--effort")
    ap.add_argument("--max-resumes", type=int, default=5)
    ap.add_argument("--timeout", type=int, default=6 * 3600)
    a = ap.parse_args()
    out, a_box, b_box = Path(a.out).resolve(), Path(a.a).resolve(), Path(a.b).resolve()
    if REPO in out.parents:
        sys.exit("The comparison folder must be outside the repository.")
    model, effort = a.model or DEFAULTS[a.cli][0], a.effort or DEFAULTS[a.cli][1]
    prepare(out, a_box, b_box, a.tag)
    runs = out.parent / f"{out.name}-runs"
    runs.mkdir(exist_ok=True)
    (runs / "sides.json").write_text(json.dumps({"rebuild-a": str(a_box), "rebuild-b": str(b_box), "ours": a.tag}),
                                     encoding="utf-8")
    state_file = runs / "state.json"
    state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {"session": None, "runs": []}

    def runner(prompt, session):
        if a.cli == "claude":
            return rb.claude_run(out, prompt, session, model, effort, a.timeout)
        return rb.codex_run(out, prompt, session, model, effort, a.timeout, None)

    def save(raw, entry):
        (runs / f"{entry['run']:02d}.{'json' if a.cli == 'claude' else 'jsonl'}").write_text(raw, encoding="utf-8")
        state_file.write_text(json.dumps(state, indent=1), encoding="utf-8")

    def check_fn():
        return coverage_gaps(out, a_box, b_box)

    def first_pass(prompt, session):
        return runner(COMPARE if not session else prompt, session)

    result = rb.run_loop(first_pass, check_fn, state, save, a.max_resumes, model)
    if result == "pass" and "Re-checked: yes" not in (out / "comparison.md").read_text(encoding="utf-8"):
        session, data, raw, secs = runner(RECHECK, state["session"])
        entry = rb.make_entry(state, data, secs, **{"pass": "recheck"})
        state["runs"].append(entry)
        save(raw, entry)
        print(json.dumps(entry))
        gaps = check_fn()
        print("Second pass done." if not gaps else "Gaps after the second pass:", *gaps, sep="\n")


if __name__ == "__main__":
    main()
