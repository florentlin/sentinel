# Sentinel

How to work efficiently with AI agents on projects: overlays built on existing harnesses (Claude Code, Codex…), portable across them.

Academic approach: **state of the art → POC → paper**.

## Research questions

1. **Memory** — keep project and user knowledge across sessions and harnesses, reliable when information changes or contradicts itself.
2. **Judge** — decisions at fixed points of a session: routing, skills to load, retry or stop, permission requests.
3. **Portability** — what works unchanged across harnesses, and what needs an adapter.
4. **Evaluation** — measure what an overlay changes, separately from the harness and the model.

Secondary: coordination between roles, durability across model generations, external skills. Details and scope: [problem statement](0-framing/problem-statement.md); terms: [glossary](0-framing/glossary.md).

## Structure

| Folder | Contents |
|---|---|
| [`0-framing/`](0-framing/) | Problem statement, methodology, glossary |
| [`1-state-of-the-art/`](1-state-of-the-art/) | Cross-cutting synthesis, per-axis syntheses, tools, sources; dated raw notes in `notes/` |
| `2-poc/` | Rebuilt step by step after the state of the art |
| [`3-paper/`](3-paper/) | Writing |
| [`decisions/`](decisions/) | Structural decisions (ADRs) |
| [`archive/`](archive/) | Superseded design state of 2026-10-03: POC v0, decisions 0002, 0003, 0005 |
| [`tools/`](tools/) | Repository checks (`check_repo.py`), document challenge (`challenge.py`) |

[`AGENTS.md`](AGENTS.md): rules for AI agents, single source; [`CLAUDE.md`](CLAUDE.md) imports it.

## Progress

| Phase | Status |
|---|---|
| Framing | v2.1 — 2026-11-16 ([decision 0008](decisions/0008-reframing.md), [decision 0009](decisions/0009-critique-triage.md)), after the challenge of 2026-11-06 and three independent rebuilds; reports under tag `reviews-end-2026-11-16` |
| State of the art | Verified review — 2026-09-24: 9 axes, 246 sources re-read in their primary version; additions on 2026-10-02 (276 sources); rerun next, around the research questions and from the [work list](decisions/0009-critique-triage.md#state-of-the-art-work-list) |
| POC | Design v0 archived on 2026-11-06 (tag `v0-design-2026-10-03`), never run; rebuilt step by step after the state of the art |
| Paper | Not started |
