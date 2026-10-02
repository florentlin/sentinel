# Capture of the loaded context

Shows what each CLI actually sends to the model, without a key or a paid call: a local fake server ([`mock.py`](mock.py)) records the requests and replies "OK". Used for experiment E3 ([protocol](../protocol.md)) and to validate the adapters of the [template](../template/).

## Usage

```sh
./run-all.sh [OUT_DIR]                       # template variants × installed CLIs, then summary
./capture.sh codex ../template /tmp/c.jsonl  # one capture (claude, claude-bedrock, claude-vertex, codex, opencode)
python3 summary.py ../template /tmp/*.jsonl  # AGENTS.md loaded? skills listed?
CAPTURE_HOME_SEED=DIR ./capture.sh ...       # copy DIR into the throwaway HOME first (user-level skills)
```

Each CLI runs with an empty environment and a throwaway `HOME`. The captures contain the tools' system prompts: do not commit them.

## Results from 2026-09-24

Versions: Claude Code 2.1.281, Codex CLI 0.156.1, OpenCode 1.18.32. One "Reply with OK." request per case.

| Template variant | Claude Code | Codex | OpenCode |
|---|---|---|---|
| Full: `CLAUDE.md` = `@AGENTS.md`, `.claude/skills` link | `AGENTS.md` loaded, 5/5 skills | loaded, 5/5 | loaded, 5/5 |
| No `CLAUDE.md` | loaded (fallback), 5/5 | loaded, 5/5 | loaded, 5/5 |
| `CLAUDE.md` that does not import `AGENTS.md` | **not loaded**, 5/5 | loaded, 5/5 | loaded, 5/5 |
| No `.claude/skills` link | loaded, **0/5** | loaded, 5/5 | loaded, 5/5 |
| Skills only in `.claude/skills/` | loaded, 5/5 | loaded, **0/5** | loaded, 5/5 |

- **Skills.** Claude Code does not read `.agents/skills/`, and Codex does not read `.claude/skills/`. The `.claude/skills` → `../.agents/skills` link is enough, although the [documentation](https://code.claude.com/docs/en/skills) only describes per-skill links. OpenCode reads both folders and lists each skill only once.
- **Claude Code's `AGENTS.md` fallback.** Without `CLAUDE.md`, it worked in the four configurations tested: direct API, telemetry and nonessential traffic turned off, Bedrock, Vertex. A `CLAUDE.md` that does not import `AGENTS.md` masks it.
- **Skill list budget.** In Claude Code, it is 1% of the context window, with a fallback of 8,000 characters ([environment variables](https://code.claude.com/docs/en/env-vars), `SLASH_COMMAND_TOOL_CHAR_BUDGET`). With the 12 skills provided by this installation, in Bedrock or Vertex mode (without the 1M-token window announced for the direct API), 2 of the template's 5 skills were listed without a description, hence without a trigger for the model.
- **Minor differences.** Claude Code strips the HTML comments from `AGENTS.md`; Codex and OpenCode pass them through. OpenCode sends one more request per session, for the title.
- **Fixed prefix**, in KB of JSON for the main request: Claude Code 82, Codex 42, OpenCode 33. It is an order of magnitude: it depends on the tools enabled and does not convert directly into tokens.

## Results from 2026-10-02: user-level skills

Versions: Claude Code 2.1.287, Codex CLI 0.156.1, OpenCode 1.18.32. Workspace: the template without its project skills; the 5 skills placed in the throwaway `HOME`.

| User-level location | Claude Code | Codex | OpenCode |
|---|---|---|---|
| `~/.agents/skills/` | 0/5 | 5/5 | 5/5 |
| `~/.claude/skills/` | 5/5 | 0/5 | 5/5 |
| `~/.agents/skills/` + link `~/.claude/skills` → `.agents/skills` | **5/5** | **5/5** | **5/5** |
| `~/.config/opencode/skills/` | 0/5 | 0/5 | 5/5 |
| `~/.codex/skills/` (`$CODEX_HOME`) | 0/5 | 5/5 | 0/5 |

- **One shared folder works.** A workstation-level `~/.agents/skills/` plus one link serves the three CLIs, as at project level. No conversion is needed: the format is the same.
- **Same skill at both levels.** Codex lists it twice (two roots), which spends context; Claude Code and OpenCode list it once. Keep each skill at one level.
- **Name collisions.** A project skill named `verify` collided with a skill of the same name already present in this Claude Code environment, which disambiguated it with a path prefix. The template now uses `review-deliverable`. Prefer specific names.

## Limitations

No real task is run: the bench checks what is loaded, not what the model does with it. The Claude Code installation in this environment provides its own skills and tools. The results hold for these versions and should be replayed with each update.
