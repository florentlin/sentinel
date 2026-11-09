# Sentinel

How to work efficiently with AI agents on projects.

Academic approach: **state of the art → POC → paper**.

**Reframing in progress** ([decision 0007](decisions/0007-reframing-and-clean-up.md)): the POC design of 2026-10-03 is archived; the framing is revised before the state of the art is rerun.

## Research questions

1. **Coordination** — parallel or dependent roles, informed of the others without saturating their context.
2. **Evolving context** — continuous, heterogeneous, sometimes contradictory information.
3. **Agnosticism** — Claude Code, Codex, OpenCode, direct API.
4. **Economics** — tokens, cost, time.
5. **Model adaptation** — calibrating the harness and reasoning effort.
6. **Durability** — a new model every month.
7. **Evaluation** — measuring the quality of the system built around a model, separately from the model (the method, no hypothesis).
8. **Base and specialization** — a common model, a setup per project type.
9. **Security and confidentiality** — client data and projects.

Details, hypotheses and envisioned form: [problem statement](0-framing/problem-statement.md).

## Structure

| Folder | Contents |
|---|---|
| [`0-framing/`](0-framing/) | Problem statement, methodology, glossary |
| [`1-state-of-the-art/`](1-state-of-the-art/) | Cross-cutting synthesis, per-axis syntheses, tools, sources; dated raw notes in `notes/` |
| `2-poc/` | Rebuilt step by step after the state of the art |
| [`3-paper/`](3-paper/) | Writing |
| [`decisions/`](decisions/) | Structural decisions (ADRs) |
| [`archive/`](archive/) | Superseded design state of 2026-10-03: POC v0, decisions 0002, 0003, 0005 |
| [`reviews/`](reviews/) | Challenge reports, dated |
| [`tools/`](tools/) | Repository checks (`check_repo.py`), document challenge (`challenge.py`) |

[`AGENTS.md`](AGENTS.md): rules for AI agents, single source; [`CLAUDE.md`](CLAUDE.md) imports it.

## Progress

| Phase | Status |
|---|---|
| Framing | v1.3 — 2026-10-02; challenged on 2026-11-06 ([reports](reviews/2026-11-06/claude-fable/)); revision in progress |
| State of the art | Verified review — 2026-09-24: 9 axes, 246 sources re-read in their primary version; additions on 2026-10-02 (276 sources); challenged on 2026-11-06; rerun after the reframing |
| POC | Design v0 archived on 2026-11-06 (tag `v0-design-2026-10-03`), never run |
| Paper | Not started |
