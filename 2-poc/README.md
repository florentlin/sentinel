# POC

Status as of 2026-10-02: designed, not yet run. Platforms chosen (Claude Code and Codex on subscriptions, OpenCode with DeepSeek); it awaits the run setup ([protocol](protocol.md#to-decide-before-launching)).

| File | Contents |
|---|---|
| [`model-v0.md`](model-v0.md) | Model specification: principles, three layers, adapters, initial routing |
| [`template/`](template/) | The ready-to-use model: `project/`, skills (`.agents/skills/`), `tools/project.py`, `AGENTS.md` |
| [`hypothesis-register.md`](hypothesis-register.md) | The hypothesis behind each component and its ablation result |
| [`protocol.md`](protocol.md) | Conditions, experiments E1 to E8, measures, procedure |
| [`scenario/`](scenario/) | Fictional project: 12 inputs, 7 contradictions, 3 checkpoints, ground truth |
| [`capture/`](capture/) | Bench that records what each CLI sends to the model (E3) |

## Checks already done

- `project.py check` accepts the scenario's reference solution: 47 assertions, 4 questions, no errors.
- `project.py view --date` returns the expected states at J1 and J2.
- `project.py to-review` flags the deliverables that cite a superseded assertion.
- The template is loaded by Claude Code 2.1.281, Codex 0.156.1 and OpenCode 1.18.32: `AGENTS.md` and the 5 skills, via the `.claude/skills` link for Claude Code ([capture](capture/README.md), 2026-09-24).
- The same link serves skills shared at workstation level (`~/.agents/skills/`) in Claude Code 2.1.287, Codex and OpenCode ([capture](capture/README.md), 2026-10-02).
- After the translation into English (2026-10-02), `project.py` returns the same views as the French version on the reference solution (20 of 20 compared).

## Known limitations

- The dated view (`--date`) uses current statuses; the exact history comes from git.
- On Windows, a clone without `core.symlinks` turns the `.claude/skills` link into a text file: Claude Code then sees no skills. Copy the folder in that case.
- The scenario and the model have the same author (see [scenario, limitations](scenario/README.md#limitations)).
