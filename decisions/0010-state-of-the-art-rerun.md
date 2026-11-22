# 0010 — Plan of the state-of-the-art rerun

- Date: 2026-11-16
- Status: accepted (project owner, 2026-11-16)

## Context

The state of the art (reviewed 2026-10-02) is organised by nine axes, A1 to A9, that predate framing 2.1. Its rerun covers the scope of [decision 0008](0008-reframing.md#consequences) and the work list S1 to S19 of [decision 0009](0009-critique-triage.md#state-of-the-art-work-list). Token cost matters: critique runs were stopped for it on 2026-11-16.

## Decision

1. One synthesis per research question: `rq1-memory.md` to `rq7-external-skills.md`, plus `security.md` for the [constraint](../0-framing/problem-statement.md#scope). Each existing finding moves to its file, rewritten when a work-list item touches it, or is dropped as out of scope. An `aN` file is removed once empty.
2. Lots, in this order:

| Lot | Synthesis | Content |
|---|---|---|
| 1 | RQ1 Memory | S6 to S13; omnigraph (level C); native memory of ChatGPT, the Claude apps and Codex, and what an overlay memory must do to replace it; switching native memory off in each harness |
| 2 | RQ4 Evaluation | S2, S14 to S18; public project histories with tests; simulated users (S3) |
| 3 | RQ2 Judge | Routing per subtask; DSPy and GEPA; when to ask a human (S3); a hook that changes a running session's model |
| 4 | RQ3 Portability | Extension points; third-harness candidates; chat apps run by script; `AGENTS.md` read without `CLAUDE.md`; blocking updates during a batch; Chinese frontier models into `models.md` |
| 5 | RQ5 Coordination, security | S1, S4, S5, S19 |
| 6 | RQ6 Durability, RQ7 External skills | S15; `models.md`; the owner's hypothesis that skills help only on highly similar tasks; how each harness installs and updates external skills |
| 7 | Closing | Cross-cutting synthesis; gaps restated as search-based absences with their queries; hypotheses, including the points of version 1.3 on H1 to H8; [M9](0009-critique-triage.md#decision) applied to `sources.md` |

3. In each lot, one subagent reads the primary sources and writes `notes/<date>/rqN.md`: per source, the version read, date, type, level, vendor ties, the claim checked and where it stands in the source; every search query behind an absence claim. The main session writes the synthesis from these notes and re-reads in the source only the points rated blocking. The original plan named Sonnet for the Claude Code session. On 2026-11-18 the owner approved GPT-6.2 Sol at high effort in Codex for Lot 1. On 2026-11-22 the owner asked to switch research subagents to Astra. Lot 2 used GPT-6.2 Astra at medium effort for the initial source review and at owner-authorized max effort for the 2026-11-22 follow-up on the research protocol. Lot 3 and the remaining lots use GPT-6.2 Astra at max effort.
4. The owner reviewed Lots 1 and 2 individually. On 2026-11-22 the owner authorized completing the remaining research through Lot 7 and bringing back one combined synthesis for final review. Independent source searches can proceed in parallel. The remaining weekly allowance is available for this research. At the owner’s request on the same date, additional Astra reviewers at max effort independently check the final measurement design, source registry/local-model evidence and repository consistency. Experimental runs are a separate phase.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep axes A1 to A9 | They no longer match the questions: A4 is now the measurement method, A9 a constraint |
| A second agent re-reads every claim, as on 2026-09-24 | About twice the cost; kept for blocking points only |
| The main session reads everything | Higher cost per token |
| Lots in strict RQ order | RQ4 sets the method and testbed that every other question uses |
| No plan file | The order and method would live only in a commit message |

## Consequences

- On 2026-11-22 the RQ syntheses replaced the earlier axes. Coordination and memory cover A1–A2, portability covers A3, and money and elapsed time from A4 are outcomes across the comparisons. A5 feeds the judge and model timeline, A6 and A7 feed durability and evaluation, and A8 and A9 feed external skills and security. The earlier tool comparisons, OCR survey, commercial price snapshots and project-type specialization designs are retained in the historical review. Specialization remains deferred under decision 0008.

- `AGENTS.md` and the links from `0-framing/` to `aN` findings change as files move.
- The closing tags `sota-<date>` with the source notes. At the 2026-11-22 review handoff the notes are kept in the checkout so the owner can follow evidence links. The subsequent archive must retain access to the tagged copies from the syntheses.
