# 0007 — Reframing and clean-up

- Date: 2026-11-06
- Status: accepted (project owner); supersedes [0002](../archive/decisions/0002-layered-file-based-model.md), [0003](../archive/decisions/0003-fictional-scenario-and-preregistration.md) and [0005](../archive/decisions/0005-scenario-validity.md)

## Context

An independent challenge of the repository ran on 2026-11-06: one isolated Claude Code session per document, Fable 5.1, no user configuration ([reports](../reviews/2026-11-06/claude-fable/)). It raised 28 blocking points on the root files, the framing, the state of the art and the decisions. Most trace back to the framing:

- hypotheses that the planned experiments cannot falsify (H1, H4, H5, H6, H7);
- a statistical power that 8 tasks × 3 trials cannot reach;
- "harness" used in three senses;
- state-of-the-art findings that restate the project's own hypotheses.

The POC was designed on this framing and never run. No agent ever executed the template's 5 skills.

## Decision

1. Every concrete artifact (skill, benchmark, script) is tested as soon as it is created, before the next one is built. The POC is rebuilt step by step.
2. Model v0 belongs to the challenged scope: it is reframed with the framing, not taken as given.
3. The repository returns to the framing and the state of the art. Tag `v0-design-2026-10-03` marks the design state. `2-poc/`, `REVIEW-GUIDE.md` and decisions 0002, 0003 and 0005 move unchanged to [`archive/`](../archive/).
4. Order of work: reframing (research questions, scope, terms, measurement method), counter-review of the new framing (Claude Code with Fable, Codex with Sol), state of the art rerun, POC. The framing holds no hypotheses. They are written in the state of the art, as its conclusion.
5. Blocking points go to the step that resolves them: framing, root and decision points to the reframing; state-of-the-art points to the rerun.

## Consequences

- `archive/` and `reviews/` are snapshots, excluded from the link check of `tools/check_repo.py`. Archive links resolve at the tag. Report links are relative to the reviewed document.
- The framing and the state of the art link into `archive/` until the reframing rewrites them.
- Lessons from the archived template, for the rebuild:
  - `integrate-source` carries most of the logic.
  - `start-session` and `hand-over` are crutch instructions.
  - Nothing enforces the fresh context of `review-deliverable`.
  - The skills call `python3`, which is absent on Windows.
  - Nobody has checked whether agents pick the right skill.
- The capture bench (`archive/2-poc/capture/`) is the only archived artifact that was actually run (2026-09-24, 2026-10-02).
