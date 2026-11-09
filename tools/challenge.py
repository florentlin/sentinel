"""Independent challenge of the repository documents by an isolated headless CLI session.

One session per unit, in documentation order. Each session starts without user
configuration, CLAUDE.md, plugins, hooks or MCP servers, with read-only tools
and web access. The prompt holds no conclusion of the author. Output: reviews/<date>/<tool>-<model>/NN-slug.md plus the raw JSON.

Usage: python tools/challenge.py [--model fable] [--only 01,02] [--jobs 3] [--context FILE]
Existing reports are skipped, so a run can be resumed.
"""
import argparse
import datetime
import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOTA = ("Are the findings backed by the cited sources? Are conclusions stronger than the evidence? "
        "Is important work missing, or superseded by developments up to the review date?")

UNITS = [
    ("00", "root", ["README.md", "AGENTS.md", "REVIEW-GUIDE.md"],
     "Repository structure, agent rules, progress claims and open review items."),
    ("01", "problem-statement", ["0-framing/problem-statement.md"],
     "Are the research questions well posed and the hypotheses falsifiable and worth testing?"),
    ("02", "methodology", ["0-framing/methodology.md"],
     "Is the method sound, and can it separate the system's effect from the model's?"),
    ("03", "glossary", ["0-framing/glossary.md"],
     "Ambiguous, inconsistent or unused terms; terms used elsewhere but missing."),
    ("04", "sota-synthesis", ["1-state-of-the-art/README.md"], SOTA),
    ("05", "a1-coordination", ["1-state-of-the-art/a1-coordination.md"], SOTA),
    ("06", "a2-evolving-context", ["1-state-of-the-art/a2-evolving-context.md"], SOTA),
    ("07", "a3-agnosticism", ["1-state-of-the-art/a3-agnosticism.md"], SOTA),
    ("08", "a4-economics", ["1-state-of-the-art/a4-economics.md"], SOTA),
    ("09", "a5-model-adaptation", ["1-state-of-the-art/a5-model-adaptation.md"], SOTA),
    ("10", "a6-durability", ["1-state-of-the-art/a6-durability.md"], SOTA),
    ("11", "a7-evaluation", ["1-state-of-the-art/a7-evaluation.md"], SOTA),
    ("12", "a8-base-and-specialization", ["1-state-of-the-art/a8-base-and-specialization.md"], SOTA),
    ("13", "a9-security", ["1-state-of-the-art/a9-security.md"], SOTA),
    ("14", "tools", ["1-state-of-the-art/tools.md"],
     "Are the tool assessments accurate and current at the review date? Missing tools?"),
    ("15", "sources", ["1-state-of-the-art/sources.md"],
     "Are evidence levels assigned consistently? Duplicates, weak sources carrying strong claims."),
    ("22", "decisions", ["decisions/"],
     "Is each decision justified, were alternatives weighed, is it still valid?"),
]

PROMPT = """You are an independent, skeptical reviewer of a research repository about working efficiently with AI agents on client projects (state of the art, then POC, then paper). Review date: {date}.

Start with AGENTS.md and README.md for context, then read the target. Follow links to other repository files when needed to check consistency. Use web search or fetch sparingly, to check facts that may be wrong or outdated.

Target: {files}
Focus: {focus}

{context}Report the points you would challenge: unsupported or overstated claims, logical gaps, internal contradictions, contradictions with other files, untestable hypotheses, choices with a better or simpler alternative, missing risks, facts outdated at the review date, unnecessary complexity. Keep the 15 strongest at most. Do not praise, summarize or rewrite the document.

Output Markdown only, in English, nothing before the title:

# Challenge: {title}

| # | Location | Challenge | Severity | Resolves it |
|---|---|---|---|---|

- Location: file and section heading.
- Severity: blocking (invalidates a result or decision), major (weakens it), minor.
- Resolves it: the evidence, test or change that would settle the point.
- Sort by severity. Append "(unverified)" to a challenge that rests on your memory rather than on a file or page you read.

End with one line: "Checked online:" followed by the URLs you consulted, or "none".
"""


def run(unit, args, outdir, claude):
    num, slug, files, focus = unit
    md, raw = outdir / f"{num}-{slug}.md", outdir / f"{num}-{slug}.json"
    if md.exists():
        return num, "skipped", None
    prompt = PROMPT.format(date=args.date, files=", ".join(files), focus=focus, title=", ".join(files),
                           context=args.context_text)
    cmd = [claude, "-p", "--model", args.model, "--safe-mode", "--restricted", "--strict-mcp-config",
           "--tools", "Read,Grep,Glob,WebSearch,WebFetch",
           "--allowedTools", "Read,Grep,Glob,WebSearch,WebFetch",
           "--permission-mode", "dontAsk", "--no-session-persistence", "--output-format", "json"]
    proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                          cwd=ROOT, timeout=args.timeout)
    raw.write_text(proc.stdout or proc.stderr, encoding="utf-8")
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return num, "error: no JSON", None
    if data.get("is_error"):
        return num, f"error: {data.get('result')}", data
    md.write_text(data["result"].strip() + "\n", encoding="utf-8")
    return num, "ok", data


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="fable")
    p.add_argument("--only", default="")
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--timeout", type=int, default=3600)
    p.add_argument("--date", default=datetime.date.today().isoformat())
    p.add_argument("--context", help="Markdown file with context not yet in the documents (owner's direction)")
    args = p.parse_args()
    args.context_text = ""
    if args.context:
        text = Path(args.context).read_text(encoding="utf-8").strip()
        args.context_text = f"Context on {args.date}, not yet in the documents: {text}\n\n"
    claude = shutil.which("claude")
    if not claude:
        sys.exit("claude not found on PATH")
    outdir = ROOT / "reviews" / args.date / f"claude-{args.model}"
    outdir.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, args.only.split(",")))
    units = [u for u in UNITS if not only or u[0] in only]
    with ThreadPoolExecutor(args.jobs) as pool:
        for num, status, data in pool.map(lambda u: run(u, args, outdir, claude), units):
            extra = ""
            if data:
                u = data.get("usage", {})
                extra = (f" ${data.get('total_cost_usd', 0):.2f} {data.get('duration_ms', 0) / 60000:.1f} min"
                         f" in={u.get('input_tokens', 0)} cache_read={u.get('cache_read_input_tokens', 0)}"
                         f" out={u.get('output_tokens', 0)}")
            print(f"{num} {status}{extra}", flush=True)


if __name__ == "__main__":
    main()
