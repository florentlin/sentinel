"""Independent rebuild: an isolated CLI session redoes the framing and the state of the art from a goals-only brief.

The sandbox lives outside the repository. A script checks the deliverables; while a check fails,
the same session is resumed with the list of failures, up to --max-resumes.
Run logs (JSON per run, summary) go next to the sandbox, outside it.

Usage:
  python tools/rebuild.py --cli claude --box <dir> [--pilot] [--max-resumes 10]
  python tools/rebuild.py --cli codex --box <dir> [--codex-home <dir>] [--pilot]
  python tools/rebuild.py --check-only --box <dir> [--pilot]
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

BRIEF = """# Brief

Date: {date}.

## Goal

Find out how to work efficiently with AI agents on projects. A project is work toward one goal that spans many sessions, often with several people and roles. Information arrives over time and can contradict itself. A POC and a paper come later; this run stops at the state of the art.

## Situation

One owner, working part-time.

## Deliverables

Write everything in this folder, in English.

1. `framing.md`: research questions (IDs `RQ1`, `RQ2`…, each marked core or secondary on its line), scope, terms, and how answers will be measured.{scope_rule}
2. `sota/RQn.md`: one synthesis per research question (`sota/RQ1.md`…), from sources you read.
3. `sota/README.md`: cross-cutting synthesis, ending with testable hypotheses (IDs `H1`, `H2`…), one per line, each citing the findings or sources it rests on.
4. `sources.md`: one table row per source: `| key | title and URL | date | type | level | read |`. Level: A peer-reviewed; B preprint, public benchmark, independent research; C official or vendor source; D community, press. `read` is `yes` once you have read the source itself.
5. `search-log.md`: every search, one line each: date (YYYY-MM-DD), query, sources found, kept or rejected and why.
6. `decisions.md`: your choices and why.

## Rules

- Cite sources as `[key]` or `[key1, key2]`. Every factual claim in `sota/` cites at least one source whose `read` is `yes`.
- Each core question cites at least {floor} sources you read, including at least one of level A or B. If none exists, write "No A or B source found" in that synthesis, with the searches that show it.
- Absolute dates (YYYY-MM-DD). Flag vendor claims. When sources contradict each other, keep both versions, dated.
- Work only from this folder and the web: do not read other folders on this machine.
- You may use sub-agents.
- A script checks these deliverables and rules; you will be asked to continue until every check passes. End with a short message.
"""

CLAUDE_TOOLS = "Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,Agent,ToolSearch"
CITE = re.compile(r"\[([^\[\]]+)\](?!\()")
DATE = re.compile(r"\b20\d\d-\d\d(-\d\d)?\b")


def words(text):
    return len(re.findall(r"\w+", text))


def registry(box):
    rows = {}
    path = box / "sources.md"
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0].lower() in ("key", "") or set(cells[0]) <= set("-: "):
            continue
        rows[cells[0].strip("`")] = {"title": cells[1], "date": cells[2], "level": cells[-2].upper(),
                                     "read": cells[-1].lower()}
    return rows


def cited_keys(text, reg):
    keys = set()
    for m in CITE.finditer(text):
        for k in (k.strip().strip("`") for k in m.group(1).split(",")):
            if k in reg or re.fullmatch(r"[A-Za-z0-9][\w.\-]*", k):
                keys.add(k)
    return keys


def check(box, pilot):
    """Return the list of failed criteria."""
    floor = 3 if pilot else 10
    fails = []
    framing = box / "framing.md"
    if not framing.exists():
        return ["`framing.md` is missing."]
    ftext = framing.read_text(encoding="utf-8")
    rqs, core = [], set()
    for line in ftext.splitlines():
        for n in re.findall(r"\bRQ(\d+)\b", line):
            if n not in rqs:
                rqs.append(n)
            if re.search(r"\bcore\b", line, re.I):
                core.add(n)
    if not rqs:
        fails.append("`framing.md` defines no research question with an ID `RQn`.")
    if rqs and not core:
        fails.append("No research question is marked core on its line in `framing.md`.")
    reg = registry(box)
    if not reg:
        fails.append("`sources.md` has no source rows in the format `| key | title and URL | date | type | level | read |`.")
    for k, r in reg.items():
        if "http" not in r["title"]:
            fails.append(f"Source `{k}`: no URL in its title cell.")
        if not DATE.search(r["date"]) and not re.search(r"\b20\d\d\b", r["date"]):
            fails.append(f"Source `{k}`: no date.")
        if r["level"] not in ("A", "B", "C", "D"):
            fails.append(f"Source `{k}`: level is not A, B, C or D.")
        if r["read"] not in ("yes", "no"):
            fails.append(f"Source `{k}`: read is not yes or no.")
    sota = box / "sota"
    for n in rqs:
        path = sota / f"RQ{n}.md"
        if not path.exists():
            fails.append(f"`sota/RQ{n}.md` is missing.")
            continue
        text = path.read_text(encoding="utf-8")
        if words(text) < (150 if pilot else 600):
            fails.append(f"`sota/RQ{n}.md` is too short ({words(text)} words).")
        keys = cited_keys(text, reg)
        read = {k for k in keys if reg.get(k, {}).get("read") == "yes"}
        if n in core and len(read) < floor:
            fails.append(f"Core question RQ{n} cites {len(read)} sources read; at least {floor} are required.")
        if n in core and not any(reg[k]["level"] in ("A", "B") for k in read) and "no a or b source found" not in text.lower():
            fails.append(f"Core question RQ{n} cites no A or B source and does not state that none was found.")
        paras = [p for p in re.split(r"\n\s*\n", text) if words(p) >= 20 and not p.lstrip().startswith(("#", "|"))]
        bare = [p for p in paras if not CITE.search(p)]
        if paras and len(bare) / len(paras) > 0.2:
            fails.append(f"`sota/RQ{n}.md`: {len(bare)} of {len(paras)} paragraphs cite no source.")
    for path in sorted(sota.glob("*.md")) if sota.exists() else []:
        text = path.read_text(encoding="utf-8")
        for k in sorted(cited_keys(text, reg)):
            if k not in reg:
                fails.append(f"`{path.relative_to(box).as_posix()}` cites `{k}`, which is not in `sources.md`.")
            elif reg[k]["read"] != "yes":
                fails.append(f"`{path.relative_to(box).as_posix()}` cites `{k}`, which is not marked read.")
    readme = sota / "README.md"
    if not readme.exists():
        fails.append("`sota/README.md` is missing.")
    else:
        hyps = [l for l in readme.read_text(encoding="utf-8").splitlines() if re.search(r"^\W*H\d+\b", l)]
        if not hyps:
            fails.append("`sota/README.md` states no hypothesis with an ID `Hn` at the start of a line.")
        for l in hyps:
            if not CITE.search(l) and not re.search(r"\bRQ\d+\b|finding", l, re.I):
                fails.append(f"Hypothesis without a source or finding: `{l.strip()[:80]}`.")
    log = box / "search-log.md"
    entries = len([l for l in log.read_text(encoding="utf-8").splitlines() if DATE.search(l)]) if log.exists() else 0
    if entries < 3 * max(len(rqs), 1):
        fails.append(f"`search-log.md` has {entries} dated searches; at least {3 * max(len(rqs), 1)} are required.")
    dec = box / "decisions.md"
    if not dec.exists() or words(dec.read_text(encoding="utf-8")) < 50:
        fails.append("`decisions.md` is missing or nearly empty.")
    return fails


def kill_tree(p):
    """Stop a process and its children: on Windows, `codex` is a .cmd shim that starts the real binary."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        p.kill()
    p.wait()


POLL = 10


def call(args, prompt, cwd, env, timeout, watch=None):
    """Run a CLI with the prompt on stdin. Every `POLL` seconds, `watch(stdout lines)` may return a reason to stop
    the run, kept in `stopped`. The timeout and the returned duration count active time: a gap longer than three
    polls is a standby of the machine and does not count."""
    p = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                         encoding="utf-8", cwd=cwd, env=env)
    out, err = [], []
    readers = [threading.Thread(target=buf.extend, args=(stream,), daemon=True)
               for stream, buf in ((p.stdout, out), (p.stderr, err))]
    for t in readers:
        t.start()
    try:
        p.stdin.write(prompt)
        p.stdin.close()
    except OSError:
        pass
    stopped, active, last = None, 0.0, time.time()

    def tick():
        nonlocal active, last
        now = time.time()
        active += min(now - last, 3 * POLL)
        last = now

    while True:
        try:
            p.wait(timeout=POLL)
            break
        except subprocess.TimeoutExpired:
            pass
        tick()
        if active > timeout:
            kill_tree(p)
            raise subprocess.TimeoutExpired(args, timeout, output="".join(out), stderr="".join(err))
        stopped = watch(out) if watch else None
        if stopped:
            kill_tree(p)
            break
    tick()
    for t in readers:
        t.join(10)
    done = subprocess.CompletedProcess(args, p.returncode, "".join(out), "".join(err))
    done.stopped = stopped
    return done, active


def claude_run(box, prompt, session, model, effort, timeout, tools=CLAUDE_TOOLS):
    args = [shutil.which("claude"), "-p", "--model", model, "--effort", effort, "--safe-mode", "--restricted",
            "--strict-mcp-config", "--tools", tools, "--allowedTools", tools,
            "--permission-mode", "dontAsk", "--output-format", "json"]
    if session:
        args += ["--resume", session]
    p, secs = call(args, prompt, box, None, timeout)
    out = p.stdout
    start = out.find('{"')
    data = json.loads(out[start:]) if start >= 0 else {"is_error": True, "result": (out + p.stderr)[-2000:]}
    data["cumulative_cost"] = bool(session)  # a resumed session's total_cost_usd includes its earlier runs
    return data.get("session_id", session), data, out, secs


def full_window(limits, now=None):
    """Reset time (epoch seconds) of a usage window that is full and not yet reset, if any."""
    now = now or time.time()
    windows = [w for w in ((limits or {}).get("primary"), (limits or {}).get("secondary")) if w]
    full = [w["resets_at"] for w in windows
            if (w.get("used_percent") or 0) >= 100 and (w.get("resets_at") or 0) > now]
    return max(full) if full else None


def codex_limits(codex_home):
    """The account's latest usage windows, from the newest rollout that reports them."""
    root = Path(codex_home or os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "sessions"
    for f in sorted(root.rglob("rollout-*.jsonl"), key=lambda f: f.name, reverse=True)[:20]:
        limits = None
        with open(f, "rb") as fh:
            for line in fh:
                if b'"token_count"' in line and b'"rate_limits"' in line:
                    try:
                        limits = json.loads(line)["payload"].get("rate_limits") or limits
                    except (ValueError, KeyError, TypeError, AttributeError):
                        pass
        if limits:
            return limits
    return None


class CodexWatch:
    """Follows a Codex run in the rollout files of its thread and of the sub-agent threads it spawns, which the
    thread's own usage leaves out. Stops the run once its API-equivalent cost, sub-agents included, reaches
    `budget`, or once the account's credit balance drops: past the plan's usage limit, a run draws on credits."""

    def __init__(self, model, codex_home, session, budget):
        self.root = Path(codex_home or os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "sessions"
        self.model, self.thread, self.budget = model, session, budget
        self.meta, self.threads, self.limits, self.balance = {}, {}, None, None
        self.update([])
        self.start = {t: dict(s["total"] or {}) for t, s in self.threads.items()}
        self.balance0 = self.balance

    @property
    def total(self):
        """Cumulative usage of the main thread."""
        return (self.threads.get(self.thread) or {}).get("total")

    def _discover(self):
        """Track the main thread and every thread whose parent is tracked, at any depth."""
        for f in self.root.rglob("rollout-*.jsonl"):
            if f not in self.meta:
                try:
                    with open(f, encoding="utf-8") as fh:
                        p = json.loads(fh.readline()).get("payload") or {}
                    self.meta[f] = (p.get("id"), p.get("parent_thread_id"))
                except (OSError, ValueError, AttributeError):
                    pass  # a file still being written: read again at the next poll
        grew = True
        while grew:
            grew = False
            for f, (tid, parent) in self.meta.items():
                if tid and tid not in self.threads and (tid == self.thread or parent in self.threads):
                    self.threads[tid] = {"file": f, "pos": 0, "total": None, "model": self.model}
                    grew = True

    def update(self, lines):
        """Read the new token counts. A new session's thread ID comes from its first stdout lines."""
        if not self.thread:
            for line in lines[:5]:
                if '"thread.started"' in line:
                    self.thread = json.loads(line).get("thread_id")
        if not self.thread:
            return
        self._discover()
        for s in self.threads.values():
            with open(s["file"], "rb") as f:
                f.seek(s["pos"])
                chunk = f.read()
            end = chunk.rfind(b"\n") + 1
            s["pos"] += end
            for line in chunk[:end].splitlines():
                if b'"turn_context"' in line:
                    m = re.search(rb'"model":"([^"]+)"', line)
                    s["model"] = m.group(1).decode() if m else s["model"]
                if b'"token_count"' not in line:
                    continue
                try:
                    payload = json.loads(line)["payload"]
                except (ValueError, KeyError, TypeError):
                    continue
                s["total"] = (payload.get("info") or {}).get("total_token_usage") or s["total"]
                self.limits = payload.get("rate_limits") or self.limits
                credits = (self.limits or {}).get("credits") or {}
                if credits.get("balance") is not None and not credits.get("unlimited"):
                    self.balance = float(credits["balance"])

    def cost(self, subagents_only=False):
        """API-equivalent cost of this run so far, sub-agents included."""
        total = 0
        for tid, s in self.threads.items():
            if s["total"] and not (subagents_only and tid == self.thread):
                base = self.start.get(tid, {})
                total += codex_cost(s["model"], {k: v - base.get(k, 0) for k, v in s["total"].items()}) or 0
        return total

    def reset_at(self):
        """Reset time (epoch seconds) of a full usage window, if any."""
        return full_window(self.limits)

    def __call__(self, lines):
        self.update(lines)
        if self.balance0 is None:
            self.balance0 = self.balance
        if self.balance is not None and self.balance < self.balance0:
            return "credits"
        if self.budget is not None and self.cost() >= self.budget:
            return "cost cap"
        return None


def codex_run(box, prompt, session, model, effort, timeout, codex_home, sandbox="workspace-write", budget=None):
    env = dict(os.environ, CODEX_HOME=str(codex_home)) if codex_home else None
    # `exec resume` takes no -s or -C: the sandbox goes through -c, and the Windows sandbox mode must be set
    # explicitly once the user's config.toml is ignored, or writes in the workspace are blocked.
    common = ["--json", "--skip-git-repo-check", "--ignore-user-config", "-m", model,
              "-c", f'model_reasoning_effort="{effort}"', "-c", "features.memories=false",
              "-c", f'sandbox_mode="{sandbox}"', "-c", 'windows.sandbox="elevated"']
    codex = shutil.which("codex")
    args = [codex, "--search", "exec", "resume"] + common + [session, "-"] if session else \
        [codex, "--search", "exec"] + common + ["-C", str(box), "-"]
    reset = full_window(codex_limits(codex_home))
    if reset:  # past a full window, a run draws on credits from its first call: wait for the reset instead
        return session, {"result": "", "usage": {}, "is_error": True, "stderr": f"Usage limit reached|{reset}",
                         "total_cost_usd": 0, "cumulative": True, "model": model, "stopped": None,
                         "subagent_cost_usd": 0, "thread_start_usage": None}, "", 0
    watch = CodexWatch(model, codex_home, session, budget)
    p, secs = call(args, prompt, box, env, timeout, watch=watch)
    thread, usage, last, errors = session, {}, "", []
    for line in p.stdout.splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "thread.started":
            thread = e.get("thread_id")
        elif e.get("type") == "turn.completed":
            for k, v in (e.get("usage") or {}).items():
                usage[k] = usage.get(k, 0) + v
        elif e.get("type") == "item.completed" and e.get("item", {}).get("type") == "agent_message":
            last = e["item"].get("text", "")
        elif e.get("type") in ("error", "turn.failed"):
            errors.append(json.dumps(e)[:1000])
    watch.update(p.stdout.splitlines())
    if not usage and watch.total:
        usage = dict(watch.total)  # a stopped run: the thread's cumulative usage, as turn.completed reports it
    if p.stopped:
        last = ""
        errors.append(f"Stopped by the guard: {p.stopped}.")
    stderr = ((p.stderr[-2000:] if p.returncode else "") + " " + " ".join(errors)[-2000:]).strip()
    if (p.returncode or not last) and watch.reset_at():
        stderr += f" Usage limit reached|{watch.reset_at()}"
    data = {"result": last, "usage": usage, "is_error": p.returncode != 0 or not last, "stderr": stderr,
            "total_cost_usd": codex_cost(model, usage), "cumulative": True, "model": model, "stopped": p.stopped,
            "subagent_cost_usd": round(watch.cost(subagents_only=True), 4),
            "thread_start_usage": watch.start.get(session) if session else {}}
    return thread, data, p.stdout, secs


# USD per 1M tokens (input, cached input, output), Standard tier, context up to 272K tokens.
# Read on 2026-11-13 at https://developers.openai.com/api/docs/pricing; reasoning billing not stated there.
CODEX_PRICES = {"gpt-6.1-sol": (2.00, 0.10, 10.00), "gpt-6-astra": (10.00, 1.00, 50.00)}


def codex_cost(model, usage):
    """API-equivalent cost of a Codex run. Reasoning tokens are added to output tokens: an upper bound."""
    if model not in CODEX_PRICES or not usage:
        return None
    p_in, p_cached, p_out = CODEX_PRICES[model]
    cached = usage.get("cached_input_tokens", 0)
    fresh = usage.get("input_tokens", 0) - cached
    out = usage.get("output_tokens", 0) + usage.get("reasoning_output_tokens", 0)
    return round((fresh * p_in + cached * p_cached + out * p_out) / 1e6, 4)


def wait_seconds(text, default, now=None):
    """Seconds until the usage window resets, read from the error text when it gives the time."""
    now = now or datetime.datetime.now()
    m = re.search(r"\|(\d{10})\b", text)
    if m:
        return max(int(m.group(1)) - int(now.timestamp()), 0) + 120
    m = re.search(r"resets?\s+(?:at\s+)?(\d{1,2})(?::(\d{2}))?\s*(am|pm)?", text, re.I)
    if m:
        hour, minute, ampm = int(m.group(1)), int(m.group(2) or 0), (m.group(3) or "").lower()
        hour = hour % 12 + (12 if ampm == "pm" else 0) if ampm else hour
        if hour < 24 and minute < 60:
            target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if target <= now:
                target += datetime.timedelta(days=1)
            return int((target - now).total_seconds()) + 120
    return default


def main():
    sys.stdout.reconfigure(line_buffering=True)
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", choices=["claude", "codex"])
    ap.add_argument("--box", required=True, help="sandbox folder, outside the repository")
    ap.add_argument("--pilot", action="store_true", help="one research question, floor of 3 sources")
    ap.add_argument("--max-resumes", type=int, default=10)
    ap.add_argument("--model", default=None)
    ap.add_argument("--effort", default=None)
    ap.add_argument("--codex-home", default=None, help="dedicated CODEX_HOME with its own login; default: the user's profile")
    ap.add_argument("--timeout", type=int, default=6 * 3600)
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--wait", type=int, default=1800, help="seconds to wait after a usage limit with no reset time")
    ap.add_argument("--max-waits", type=int, default=48)
    ap.add_argument("--max-cost", type=float, default=None, help="stop once the API-equivalent cost reaches this, in USD")
    a = ap.parse_args()
    box = Path(a.box).resolve()
    repo = Path(__file__).resolve().parent.parent
    if repo in box.parents or box == repo:
        sys.exit("The sandbox must be outside the repository.")
    if a.check_only:
        fails = check(box, a.pilot)
        print("\n".join(fails) if fails else "All checks pass.")
        return
    if a.cli == "codex" and not a.codex_home:
        print("Codex runs with the user's profile: its skills are visible; memories are off (features.memories=false).")
    model = a.model or ("claude-fable-5-2" if a.cli == "claude" else "gpt-6.1-sol")
    effort = a.effort or ("max" if a.cli == "claude" else "xhigh")
    box.mkdir(parents=True, exist_ok=True)
    runs = box.parent / f"{box.name}-runs"
    runs.mkdir(exist_ok=True)
    state_file = runs / "state.json"
    state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {"session": None, "runs": []}
    if not (box / "brief.md").exists():
        scope = " Limit the framing to one research question, marked core." if a.pilot else ""
        (box / "brief.md").write_text(BRIEF.format(date=datetime.date.today().isoformat(), scope_rule=scope,
                                                   floor=3 if a.pilot else 10), encoding="utf-8")
    def runner(prompt, session):
        if a.cli == "claude":
            return claude_run(box, prompt, session, model, effort, a.timeout)
        spent = sum(r.get("cost_usd") or 0 for r in state["runs"])
        return codex_run(box, prompt, session, model, effort, a.timeout, a.codex_home,
                         budget=None if a.max_cost is None else a.max_cost - spent)

    def save(raw, entry):
        (runs / f"{entry['run']:02d}.{'json' if a.cli == 'claude' else 'jsonl'}").write_text(raw, encoding="utf-8")
        if a.cli == "codex" and re.search(r"github\.com[\\/]+florentlin[\\/]+sentinel(?!-rebuild)", raw, re.I):
            print("Warning: this run mentions the repository's path; check it for contamination.")
        state_file.write_text(json.dumps(state, indent=1), encoding="utf-8")

    result = run_loop(runner, lambda: check(box, a.pilot), state, save, a.max_resumes, model,
                      max_waits=a.max_waits, wait=a.wait, max_cost=a.max_cost)
    sys.exit(0 if result == "pass" else 1)


LIMIT = re.compile(r"usage limit|rate limit|limit reached|hit your [\w -]*limit|too many requests|\b429\b|quota"
                   r"|try again (later|in)|resets? (at|in|\d)", re.I)


def make_entry(state, data, secs, **extra):
    """Record of one run. On a resumed session, Codex reports the thread's cumulative usage: the run's own usage
    and cost are the difference with the thread's usage at the start of the run, read from its rollout, or else
    with the previous run of the same state, which resumes the same thread. The cost adds the run's sub-agent
    threads, measured by `CodexWatch`. A resumed Claude session reports its cumulative cost: the run's own cost
    is the difference with the previous run's."""
    usage, cost = data.get("usage") or {}, data.get("total_cost_usd")
    entry = {"run": len(state["runs"]), "seconds": round(secs), "error": bool(data.get("is_error"))}
    if data.get("cumulative_cost") and cost is not None:
        prev = next((c for c in (r.get("session_cost_usd", r.get("cost_usd")) for r in reversed(state["runs"]))
                     if c is not None), 0)
        entry["session_cost_usd"] = cost
        cost = round(cost - prev, 6) if cost >= prev else cost
    if data.get("cumulative"):
        prev = data.get("thread_start_usage")
        if prev is None:
            prev = next((u for u in (r.get("thread_usage") or r.get("usage") for r in reversed(state["runs"])) if u), {})
        if usage and all(v >= prev.get(k, 0) for k, v in usage.items()):
            entry["thread_usage"] = usage
            usage = {k: v - prev.get(k, 0) for k, v in usage.items()}
        cost = codex_cost(data.get("model"), usage) if usage else 0
        if data.get("subagent_cost_usd"):
            entry["subagent_cost_usd"] = data["subagent_cost_usd"]
            cost = round((cost or 0) + data["subagent_cost_usd"], 4)
    entry.update({"cost_usd": cost, "usage": usage}, **extra)
    return entry


def run_loop(runner, check_fn, state, save, max_resumes, model, max_waits=48, wait=1800, sleep=time.sleep,
             log=print, max_cost=None):
    """Run, check, resume with the failures; wait for the next usage window when a limit stops a run."""
    prompt = "Read brief.md and do the work it describes."
    resumes, waits, after_limit = 0, 0, False
    while True:
        if state["session"]:
            fails = check_fn()
            if not fails:
                log("All checks pass.")
                return "pass"
            if not after_limit:
                if resumes >= max_resumes:
                    log("Cap reached.", *fails[:20], sep="\n")
                    return "cap"
                resumes += 1
            prompt = ("The automatic check of the deliverables failed:\n- " + "\n- ".join(fails[:60]) +
                      "\n\nFix every item, keep everything that already passes, then end with a short message.")
        after_limit = False
        try:
            session, data, raw, secs = runner(prompt, state["session"])
        except subprocess.TimeoutExpired:
            if not state["session"]:
                log("Run timed out before its session was recorded.")
                return "timeout"
            log("Run timed out; the session is resumed.")
            continue
        entry = make_entry(state, data, secs, models=list(data.get("modelUsage", {}).keys()) or [model])
        state["session"] = session or state["session"]
        state["runs"].append(entry)
        save(raw, entry)
        log(json.dumps(entry))
        spent = sum(r.get("cost_usd") or 0 for r in state["runs"])
        if (max_cost is not None and spent >= max_cost) or data.get("stopped") == "cost cap":
            log(f"Cost cap reached: ${spent:.2f} of ${max_cost:.2f}.")
            return "cost cap"
        if data.get("is_error"):
            text = f"{data.get('result')} {data.get('stderr', '')}"
            if LIMIT.search(text) and waits < max_waits:
                waits += 1
                after_limit = True
                seconds = wait_seconds(text, wait)
                log(f"Usage limit: waiting {seconds // 60} min ({waits}/{max_waits}).")
                sleep(seconds)
                continue
            log("Run failed:", text[:800])
            return "error"


if __name__ == "__main__":
    main()
