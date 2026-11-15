"""Stage 2a of the independent rebuild: critique rounds and source spot-check, by fresh sessions of the same family.

critique: fresh read-only sessions challenge each deliverable; the rebuild session then fixes or justifies
every blocking and major point, and the completion checks run again. Rounds continue until a round from the
second on finds no blocking point, up to --max-rounds.
spotcheck: a fresh session re-reads the sources behind a random sample of cited claims; above --threshold of
mismatches, the rebuild fixes them and a new sample is drawn, up to --max-iterations.

Usage:
  python tools/review_rebuild.py critique --cli claude|codex --box <dir> [--max-rounds 4] [--units framing,RQ1]
  python tools/review_rebuild.py spotcheck --cli claude|codex --box <dir> [--sample 20] [--threshold 0.1]
  [--max-cost USD]: cap for the whole rebuild, stage 1 included; critic and checker sessions are recorded under
  `reviews` in the state. A session stopped by a usage limit waits for the window to reset.
Logs go to <box>-runs/.
"""
import argparse
import datetime
import hashlib
import json
import random
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rebuild as rb  # noqa: E402

READ_TOOLS = "Read,Glob,Grep,WebSearch,WebFetch,ToolSearch,Agent"
DEFAULTS = {"claude": ("claude-fable-5-2", "max"), "codex": ("gpt-6.1-sol", "max")}

CRITIC = """You are an independent, skeptical reviewer. This folder holds a research rebuild: a framing and a state of the art about working efficiently with AI agents on projects, written from brief.md. Review date: {date}.

Read brief.md, then the target. Read other files of this folder when needed to check consistency. Use web search or fetch to check facts that may be wrong, outdated, or not supported by the cited source. Do not read folders outside this one. Do not modify any file.

Target: {target}
Focus: {focus}

Report the points you would challenge: unsupported or overstated claims, claims the cited source does not support, logical gaps, internal contradictions, contradictions with other files, untestable hypotheses, important work missing or superseded at the review date, choices with a better or simpler alternative, unnecessary complexity. Keep the 15 strongest at most. Do not praise, summarize or rewrite the document.

Output Markdown only, in English, nothing before the title:

# Challenge: {target}

| # | Location | Challenge | Severity | Resolves it |
|---|---|---|---|---|

- Location: file and section heading.
- Severity: blocking (invalidates a result or a conclusion), major (weakens it), minor.
- Resolves it: the evidence, test or change that would settle the point.
- Sort by severity. Append "(unverified)" to a challenge that rests on your memory rather than on a file or page you read.
"""

FOCUS = {
    "framing": "Are the research questions well posed for the goal in brief.md? Scope, terms and measurement: gaps, ambiguities, parts that cannot be tested.",
    "README": "Do the cross-cutting findings follow from the syntheses, and can each hypothesis be tested?",
    "sources": "Are levels and read status consistent? Weak sources carrying strong claims, duplicates, missing dates.",
    "RQ": "Are the findings backed by the cited sources? Conclusions stronger than the evidence? Important work missing or superseded at the review date?",
}

RESPOND = """Independent reviewers challenged your deliverables (review round {k}). Their reports follow.

For each blocking and major point: fix the deliverables, or justify in `decisions.md` why you do not. Record every point in `decisions.md`, under a section "Review round {k}", one line each: report, point number, "fixed" or "justified", and how. Minor points are optional. Keep every rule of brief.md, then end with a short message.

{reports}"""

SPOT = """You are checking citations. For each claim below, read the cited source itself (fetch the URL; use sub-agents if useful) and judge whether it supports the claim as written. Do not modify any file.

Output only a JSON array, one object per claim, in the same order: {{"id": <id>, "verdict": "supported" | "partially" | "not supported" | "unreachable", "note": "<one sentence: the passage that supports it, or what differs>"}}.

{claims}"""

FIX = """A check re-read the sources behind a sample of your citations. These claims are not supported, or only partly, by the source they cite:

{items}

Correct each claim, qualify it, cite a source that supports it, or remove it. Keep every rule of brief.md, then end with a short message."""


def units(box, only):
    found = [("framing", "framing.md"), ("README", "sota/README.md"), ("sources", "sources.md")]
    found += [(p.stem, f"sota/{p.name}") for p in sorted((box / "sota").glob("RQ*.md"))]
    return [u for u in found if not only or u[0] in only]


LOCK = threading.Lock()
SLEEP = time.sleep
MAX_WAITS = 48


class CapReached(Exception):
    pass


def session_call(cli, box, prompt, session, model, effort, timeout, read_only, budget=None):
    if cli == "claude":
        return rb.claude_run(box, prompt, session, model, effort, timeout, tools=READ_TOOLS if read_only else rb.CLAUDE_TOOLS)
    return rb.codex_run(box, prompt, session, model, effort, timeout, None,
                        sandbox="read-only" if read_only else "workspace-write", budget=budget)


def load(runs):
    return json.loads((runs / "state.json").read_text(encoding="utf-8"))


def spent(state):
    """API-equivalent cost of the rebuild so far: its runs and the stage 2a sessions."""
    return sum(r.get("cost_usd") or 0 for r in state["runs"] + state.get("reviews", []))


def fresh_call(a, box, runs, prompt, model, effort, label, share=1):
    """A read-only session for a critic or a checker, recorded under `reviews` in the state. A usage limit waits
    for the window to reset; the cap raises CapReached. `share`: sessions running in parallel."""
    data, raw = {"is_error": True, "result": "no session ran"}, ""
    for _ in range(MAX_WAITS + 1):
        with LOCK:
            left = None if a.max_cost is None else a.max_cost - spent(load(runs))
        if left is not None and left <= 0:
            raise CapReached
        try:
            _, data, raw, secs = session_call(a.cli, box, prompt, None, model, effort, a.timeout, True,
                                              budget=None if left is None else left / share)
        except subprocess.TimeoutExpired:
            print(f"{label}: timed out; started again.", flush=True)
            continue
        entry = rb.make_entry({"runs": []}, data, secs, stage="2a", label=label)
        entry.pop("run")
        with LOCK:
            state = load(runs)
            state.setdefault("reviews", []).append(entry)
            (runs / "state.json").write_text(json.dumps(state, indent=1), encoding="utf-8")
        if data.get("stopped") == "cost cap":
            raise CapReached
        text = f"{data.get('result')} {data.get('stderr', '')}"
        if not (data.get("is_error") and rb.LIMIT.search(text)):
            break
        seconds = rb.wait_seconds(text, 1800)
        print(f"{label}: usage limit, waiting {seconds // 60} min.", flush=True)
        SLEEP(seconds)
    return data, raw


def severities(report):
    rows = [r for r in report.splitlines() if re.match(r"^\|\s*\d+\s*\|", r)]
    count = {"blocking": 0, "major": 0, "minor": 0}
    for r in rows:
        cells = [c.strip().lower() for c in r.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[3] in count:
            count[cells[3]] += 1
    return count


def respond_and_check(a, box, runs, prompt, model, effort, log):
    """Resume the rebuild session with a prompt, then enforce the completion checks, within the cost cap."""
    state_file = runs / "state.json"
    state = load(runs)

    def runner(p, session):
        left = None if a.max_cost is None else a.max_cost - spent(state)
        return session_call(a.cli, box, p, session, model, effort, a.timeout, False, budget=left)

    def save(raw, entry):
        (runs / f"{entry['run']:02d}.{'json' if a.cli == 'claude' else 'jsonl'}").write_text(raw, encoding="utf-8")
        state_file.write_text(json.dumps(state, indent=1), encoding="utf-8")

    for _ in range(MAX_WAITS + 1):
        if a.max_cost is not None and spent(state) >= a.max_cost:
            log("Cost cap reached.")
            return "cost cap"
        try:
            session, data, raw, secs = runner(prompt, state["session"])
        except subprocess.TimeoutExpired:
            log("Response run timed out; the session is resumed.")
            continue
        entry = rb.make_entry(state, data, secs, stage="2a")
        state["session"] = session or state["session"]
        state["runs"].append(entry)
        save(raw, entry)
        log(json.dumps(entry))
        text = f"{data.get('result')} {data.get('stderr', '')}"
        if data.get("stopped") == "cost cap" or (a.max_cost is not None and spent(state) >= a.max_cost):
            log("Cost cap reached.")
            return "cost cap"
        if not data.get("is_error"):
            break
        if not rb.LIMIT.search(text):
            log("Response run failed:", text[:800])
            return "error"
        seconds = rb.wait_seconds(text, 1800)
        log(f"Usage limit: waiting {seconds // 60} min.")
        SLEEP(seconds)
    else:
        return "limit"
    reviews = sum(r.get("cost_usd") or 0 for r in state.get("reviews", []))
    return rb.run_loop(runner, lambda: rb.check(box, False), state, save, 5, model, log=log,
                       max_cost=None if a.max_cost is None else a.max_cost - reviews)


def critique(a, box, runs, model, effort, critic):
    date = datetime.date.today().isoformat()
    for k in range(1, a.max_rounds + 1):
        outdir = runs / f"critique-r{k}"
        outdir.mkdir(exist_ok=True)
        todo = units(box, a.units)

        def one(u):
            name, target = u
            md = outdir / f"{name}.md"
            if md.exists():
                return name, md.read_text(encoding="utf-8")
            focus = FOCUS.get(name, FOCUS["RQ"])
            data, raw = fresh_call(a, box, runs, CRITIC.format(date=date, target=target, focus=focus), critic,
                                   effort, f"critique-r{k}:{name}", share=a.jobs)
            (outdir / f"{name}.raw").write_text(raw, encoding="utf-8")
            report = str(data.get("result") or "").strip()
            if data.get("is_error") or "|" not in report:
                print(f"round {k} {name}: critic failed: {report[:300]}", flush=True)
                return name, ""
            md.write_text(report + "\n", encoding="utf-8")
            return name, report

        try:
            with ThreadPoolExecutor(a.jobs) as pool:
                reports = dict(pool.map(one, todo))
        except CapReached:
            print(f"Round {k}: cost cap reached.")
            return "cost cap"
        total = {"blocking": 0, "major": 0, "minor": 0}
        for name, rep in reports.items():
            for s, n in severities(rep).items():
                total[s] += n
        print(f"round {k}: {total}", flush=True)
        if k >= 2 and total["blocking"] == 0:
            print("No blocking point from round 2 on: critique done.")
            return "done"
        body = "\n\n".join(rep for rep in reports.values() if rep)
        if not body:
            print("No report produced; stopping.")
            return "error"
        dec = box / "decisions.md"
        if dec.exists() and re.search(rf"^#+\s*Review round {k}\b", dec.read_text(encoding="utf-8"), re.M):
            print(f"Round {k}: the response is already in decisions.md.", flush=True)
            continue
        result = respond_and_check(a, box, runs, RESPOND.format(k=k, reports=body), model, effort, print)
        if result not in ("pass",):
            print(f"Round {k}: response ended with {result}.")
            return result
    print("Round cap reached.")
    return "cap"


def claims(box, rng, n, exclude):
    reg = rb.registry(box)
    pool = []
    for path in sorted((box / "sota").glob("*.md")):
        units_of_text = []
        for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8")):
            for line in block.splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if line.lstrip().startswith("|") and not set(line.strip()) <= set("|-: "):
                    units_of_text.append("; ".join(c for c in cells if c))
            prose = " ".join(l for l in block.splitlines() if not l.lstrip().startswith(("|", "#")))
            units_of_text += re.split(r"(?<=[.;])\s+(?=[A-Z(])", re.sub(r"\s+", " ", prose))
        for s in units_of_text:
            keys = [k for k in rb.cited_keys(s, reg) if k in reg]
            if keys and 12 <= len(s.split()) <= 120 and not re.search(r"\bH\d+\s*:", s):
                cid = f"{path.stem}:{hashlib.md5(s.encode()).hexdigest()[:8]}"
                if cid not in exclude:
                    pool.append({"id": cid, "file": path.name, "claim": s.strip(),
                                 "sources": [{"key": k, "ref": reg[k]["title"]} for k in keys]})
    rng.shuffle(pool)
    return pool[:n]


def parse_verdicts(text):
    start, end = text.find("["), text.rfind("]")
    try:
        return json.loads(text[start:end + 1])
    except (ValueError, json.JSONDecodeError):
        return None


def spotcheck(a, box, runs, model, effort, critic):
    rng = random.Random(a.seed)
    seen = set()
    for it in range(1, a.max_iterations + 1):
        sample = claims(box, rng, a.sample, seen)
        seen |= {c["id"] for c in sample}
        if not sample:
            print("No claim to sample.")
            return "error"
        listing = "\n".join(f"- id {c['id']}: \"{c['claim']}\" — cites: " +
                            "; ".join(f"{s['key']} ({s['ref']})" for s in c["sources"]) for c in sample)
        try:
            data, raw = fresh_call(a, box, runs, SPOT.format(claims=listing), critic, effort, f"spotcheck-{it}")
        except CapReached:
            print(f"Spot-check {it}: cost cap reached.")
            return "cost cap"
        verdicts = parse_verdicts(str(data.get("result") or ""))
        (runs / f"spotcheck-{it}.json").write_text(json.dumps({"sample": sample, "verdicts": verdicts,
                                                                 "raw_result": data.get("result")}, indent=1),
                                                    encoding="utf-8")
        if not verdicts:
            print(f"Spot-check {it}: no JSON verdicts.", str(data.get("result"))[:300])
            return "error"
        by_id = {c["id"]: c for c in sample}
        checked = [v for v in verdicts if v.get("verdict") != "unreachable"]
        bad = [v for v in checked if v.get("verdict") in ("partially", "not supported")]
        rate = len(bad) / len(checked) if checked else 1.0
        print(f"Spot-check {it}: {len(bad)} of {len(checked)} checked claims mismatch ({rate:.0%}); "
              f"{len(verdicts) - len(checked)} unreachable.", flush=True)
        if rate <= a.threshold:
            print("Spot-check passes.")
            return "pass"
        items = "\n".join(f"- {by_id.get(v.get('id'), {}).get('file', '?')}: \"{by_id.get(v.get('id'), {}).get('claim', '?')}\""
                          f" — {v.get('verdict')}: {v.get('note')}" for v in bad)
        result = respond_and_check(a, box, runs, FIX.format(items=items), model, effort, print)
        if result != "pass":
            print(f"Fix after spot-check {it} ended with {result}.")
            return result
    print("Iteration cap reached.")
    return "cap"


def main():
    sys.stdout.reconfigure(line_buffering=True)
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["critique", "spotcheck"])
    ap.add_argument("--cli", choices=["claude", "codex"], required=True)
    ap.add_argument("--box", required=True)
    ap.add_argument("--model")
    ap.add_argument("--effort")
    ap.add_argument("--critic-model", help="model for critics and checkers; default: the rebuild's model")
    ap.add_argument("--units", type=lambda s: set(s.split(",")), default=None)
    ap.add_argument("--max-rounds", type=int, default=4)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--sample", type=int, default=20)
    ap.add_argument("--threshold", type=float, default=0.10)
    ap.add_argument("--max-iterations", type=int, default=3)
    ap.add_argument("--seed", type=int, default=20261113)
    ap.add_argument("--timeout", type=int, default=6 * 3600)
    ap.add_argument("--max-cost", type=float, default=None,
                    help="API-equivalent cap in USD for the whole rebuild, stage 1 included")
    a = ap.parse_args()
    box = Path(a.box).resolve()
    runs = box.parent / f"{box.name}-runs"
    if not (runs / "state.json").exists():
        sys.exit("No rebuild state found next to the sandbox.")
    first = next((r for r in load(runs)["runs"] if r.get("models")), {})
    # A Codex rebuild session resumes with its own model; Claude runs also list the models of their sub-agents.
    model = a.model or (first["models"][0] if a.cli == "codex" and first.get("models") else DEFAULTS[a.cli][0])
    effort = a.effort or DEFAULTS[a.cli][1]
    critic = a.critic_model or model
    print(f"Rebuild model {model}, critic model {critic}, effort {effort}, cap {a.max_cost}; "
          f"spent so far ${spent(load(runs)):.2f}.", flush=True)
    result = (critique if a.stage == "critique" else spotcheck)(a, box, runs, model, effort, critic)
    print(f"Result: {result}; spent ${spent(load(runs)):.2f}.")
    sys.exit(0 if result in ("done", "pass", "cap") else 1)


if __name__ == "__main__":
    main()
