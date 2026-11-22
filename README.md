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
| [`1-state-of-the-art/`](1-state-of-the-art/) | Cross-cutting synthesis, research-question syntheses, tools, sources and dated notes |
| `2-poc/` | Rebuilt step by step after the state of the art |
| [`decisions/`](decisions/) | Structural decisions (ADRs) |
| [`tools/`](tools/) | Repository checks (`check_repo.py`), document challenge (`challenge.py`) |

[`AGENTS.md`](AGENTS.md): rules for AI agents, single source; [`CLAUDE.md`](CLAUDE.md) imports it.

## Progress

| Phase | Status |
|---|---|
| Framing | v2.1 — 2026-11-16 ([decision 0008](decisions/0008-reframing.md), [decision 0009](decisions/0009-critique-triage.md)), with the [completion-time amendment](decisions/0011-capability-and-completion-time.md) dated 2026-11-22. Critique reports under tag `reviews-end-2026-11-16` |
| State of the art | [Combined review through Lot 7](1-state-of-the-art/README.md), 2026-11-22. Seven research questions, security constraints, candidate model configurations and the closing hypotheses are ready for owner review. [Rerun plan](decisions/0010-state-of-the-art-rerun.md). |
| POC | Design v0 archived on 2026-11-06 (tag `v0-design-2026-10-03`), never run; rebuilt step by step after the state of the art |
| Paper | Not started |
