# 0009 — Triage of the rebuild critiques

- Date: 2026-11-16
- Status: accepted (project owner, 2026-11-16)

## Context

Three independent rebuilds of this research went through one or two critique rounds; their plans, stage 1 copies and tools are kept under tag `rebuild-end-2026-11-16`; the critic reports and run logs stay outside the repository. Read against our framing and state of the art, their critic reports give 28 points, M1 to M9 on the method and S1 to S19 on the state of the art ([critiques-vs-ours](../reviews/2026-11-16/critiques-vs-ours.md)). The owner accepted all of them, M2 in part. On the same day, the owner asked that the framing state the value of the results; a vendor graph store for agents, read on 2026-11-16, bets on structured shared state without measuring its effect on agent results.

## Decision

| # | Decision | Written in |
|---|---|---|
| M1 | Cost has two parts, money and human minutes, set-up and upkeep of the overlay included. A component stays when quality improves, or when quality stays within a margin δ while one cost part falls and the other stays within its margin. Results read kept, negligible or no evidence. A trade between money and minutes goes to the owner and is recorded. | [methodology](../0-framing/methodology.md#measurement) |
| M2 | Measured in addition: the owner's minutes on the repository testbed; instructions repeated or corrected per session; completion of a whole replayed history | [methodology](../0-framing/methodology.md#measurement) |
| M3 | A task budget is set before each batch; an unfinished task is a failure | [methodology](../0-framing/methodology.md#measurement) |
| M4 | Reference: the bare harness with a short hand-written `AGENTS.md` | [methodology](../0-framing/methodology.md#configurations) |
| M5 | The unit of comparison is the episode; the bootstrap resamples episodes | [methodology](../0-framing/methodology.md#measurement), [glossary](../0-framing/glossary.md) |
| M6 | Test success and blind acceptance on a sample are reported apart | [methodology](../0-framing/methodology.md#measurement) |
| M7 | The scripted user is calibrated on runs where the owner answers | [methodology](../0-framing/methodology.md#testbed-and-data) |
| M8 | A session starts with a harness start without an earlier transcript | [glossary](../0-framing/glossary.md) |
| M9 | Workshop papers are level B; the registry records the version read and vendor ties; an organisation counts once in totals | [methodology](../0-framing/methodology.md#sources-and-evidence-level) |
| V | The problem statement states the decision the results inform; RQ1 compares plain versioned files with a hand-written `AGENTS.md` against structured shared state, in accepted work per owner hour and per dollar | [problem statement](../0-framing/problem-statement.md) |
| S1–S19 | Work list of the state-of-the-art rerun | [critiques-vs-ours](../reviews/2026-11-16/critiques-vs-ours.md#state-of-the-art) |

## Alternatives considered

| Alternative | Why not |
|---|---|
| Convert human minutes to money at a fixed rate | No rate is set; a trade between the two stays an owner decision |
| Measure the owner's retained understanding (seeded defects, unaided recovery) | Measures the person, not the overlay; deferred |
| Keep RQ1 as a design question ("how should an overlay keep knowledge") | It names neither the decision it informs nor the ordinary practice it must beat |
| Three-way comparison of ours with the rebuilds (stage 2b) | Not run: the critic reports already give its main points, at no further cost |
| Further critique rounds and spot-checks | Stopped on 2026-11-16 for their token cost |
| Keep the rebuild material in the repository | Distilled into this decision; removed on 2026-11-16, kept under the tag |

## Consequences

- The rerun of the state of the art starts from S1 to S19 and applies M9 to `sources.md`.
- The power analysis of each batch also sets δ and the task budget.
