# Sentinel

How should we organize project information so people and AI agents can work efficiently together?

The [main paper](paper/framing/sentinel-framing-icml2027.pdf) frames the question through one project decision and the effort people and agents spend recording, finding and checking it.

## Research background

The [earlier framing](0-framing/problem-statement.md) and [seven research reviews](1-state-of-the-art/README.md) document the broader research program. The [standalone schema](paper/framing/project-information.html) illustrates one possible way to organize project records.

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
| Paper | Framing note, 2026-12-02. The central question is open for review. |
