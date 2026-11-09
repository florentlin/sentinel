# POC

Status as of 2026-10-03: designed, not yet run. Model v0 accepted ([decision 0002](../decisions/0002-layered-file-based-model.md)); runs on the owner's machine, Claude Code and Codex on subscriptions, OpenCode with DeepSeek last ([run setup](protocol.md#run-setup)).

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

## Next steps

1. Write `launch.py`: for each condition, task and repetition, prepare a workspace from the scenario (inputs in import order, `deliverables/` kept between checkpoints), call the CLI non-interactively (`claude -p --output-format json`, `codex exec --json`), save the deliverables and the JSON usage. Reuse the per-CLI calls of [`capture/capture.sh`](capture/capture.sh).
2. Write the deterministic graders from the [rubric](scenario/ground-truth/rubric.md): forbidden items per task, cases C1–C7, R and I1 in `project/` for condition M.
3. E2 pilot: one repetition per condition on Claude Code and on Codex with the mid-tier models; measure tokens, time and plan-limit consumption before the full E2.
4. Control agents of [decision 0005](../decisions/0005-scenario-validity.md) (do nothing, latest wins, escalate everything) on the same pilot.

## Known limitations

- The dated view (`--date`) uses current statuses; the exact history comes from git.
- On Windows, a clone without `core.symlinks` turns the `.claude/skills` link into a text file: Claude Code then sees no skills. Copy the folder in that case.
- The scenario and the model have the same author (see [scenario, limitations](scenario/README.md#limitations)).
