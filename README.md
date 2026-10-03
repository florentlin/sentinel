# Sentinel

How to work efficiently with AI agents on projects.

Academic approach: **state of the art → POC → paper**.

**Review in progress:** see [REVIEW-GUIDE.md](REVIEW-GUIDE.md).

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
| [`2-poc/`](2-poc/) | Model v0, template, hypothesis register, protocol, reference scenario, capture bench |
| [`3-paper/`](3-paper/) | Writing |
| [`decisions/`](decisions/) | Structural decisions (ADRs) |
| [`tools/`](tools/) | Repository checks (`check_repo.py`) |

[`AGENTS.md`](AGENTS.md): rules for AI agents, single source; [`CLAUDE.md`](CLAUDE.md) imports it.

## Progress

| Phase | Status |
|---|---|
| Framing | v1.3 — 2026-10-02: two owner reviews (RQ7, H4, H5, H8); v1.1 — 2026-09-24 after source verification |
| State of the art | Verified review — 2026-09-24: 9 axes, 246 sources re-read in their primary version; additions on 2026-10-02 (276 sources) |
| POC | Designed, not run: model v0 accepted (2026-10-03), template tested on Claude Code, Codex and OpenCode (project and workstation level), scenario, protocol; next: launcher and E2 pilot |
| Paper | Not started |
