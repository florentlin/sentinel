# 0009 — Triage of the rebuild critiques

- Date: 2026-11-16
- Status: accepted (project owner, 2026-11-16)

## Context

Three independent rebuilds of this research went through one or two critique rounds; their plans, stage 1 copies and tools are kept under tag `rebuild-end-2026-11-16`; the critic reports and run logs stay outside the repository. Of their 317 critic points, about 97 apply to our framing or state of the art, each checked against our text; merged, they give 28 points, M1 to M9 on the method and S1 to S19 on the state of the art. The critics' external sources were not read: each S action is a lead for the rerun, not a finding. The owner accepted all of them, M2 in part. On the same day, the owner asked that the framing state the value of the results; a vendor graph store for agents, read on 2026-11-16, bets on structured shared state without measuring its effect on agent results.

## Decision

| # | Decision | Written in |
|---|---|---|
| M1 | Cost has two parts, money and human minutes, set-up and upkeep of the overlay included. A component stays when quality improves, or when quality stays within a margin δ while one cost part falls and the other stays within its margin. Results read kept, negligible or no evidence. A trade between money and minutes goes to the owner and is recorded. | [methodology](../0-framing/methodology.md#measurement) |
| M2 | Measured in addition: the owner's minutes on the repository testbed; instructions repeated or corrected per session; completion of a whole replayed history | [methodology](../0-framing/methodology.md#measurement) |
| M3 | A task budget is set before each batch; an unfinished task is a failure. Superseded for the primary comparison on 2026-11-22 by [0011](0011-capability-and-completion-time.md) | [methodology](../0-framing/methodology.md#measurement) |
| M4 | Reference: the bare harness with a short hand-written `AGENTS.md` | [methodology](../0-framing/methodology.md#configurations) |
| M5 | The unit of comparison is the episode; the bootstrap resamples episodes | [methodology](../0-framing/methodology.md#measurement), [glossary](../0-framing/glossary.md) |
| M6 | Test success and blind acceptance on a sample are reported apart | [methodology](../0-framing/methodology.md#measurement) |
| M7 | The scripted user is calibrated on runs where the owner answers | [methodology](../0-framing/methodology.md#testbed-and-data) |
| M8 | A session starts with a harness start without an earlier transcript | [glossary](../0-framing/glossary.md) |
| M9 | Workshop papers are level B; the registry records the version read and vendor ties; an organisation counts once in totals | [methodology](../0-framing/methodology.md#sources-and-evidence-level) |
| V | The problem statement states the decision the results inform; RQ1 compares plain versioned files with a hand-written `AGENTS.md` against structured shared state, in accepted work per owner hour and per dollar | [problem statement](../0-framing/problem-statement.md) |
| S1–S19 | Work list of the state-of-the-art rerun | [below](#state-of-the-art-work-list) |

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
- The power analysis sets δ. The original task-budget rule now applies to deadline and equal-resource comparisons ([0011](0011-capability-and-completion-time.md)).

## State-of-the-art work list

Severity: the highest any critic gave. These rows record the initial critiques. The [2026-11-22 coordination review](../1-state-of-the-art/rq5-coordination.md) corrects S1’s assumption about the published study’s compute ceiling. The [durability review](../1-state-of-the-art/rq6-durability.md) updates S15 with direct verification ablations.

| # | Our text | Problem | Change | Severity |
|---|---|---|---|---|
| S1 | `README` cross-cut 3, `a1` finding 1, `a6` finding 7: 45% rule, "+81% on decomposable tasks" (kim-2025-scaling) | Preprint cited while the Nature version (260 configurations) is registered; rule from a non-significant coefficient, broken by the paper's own means; software rows omitted; not compute-matched | Read and name the version; abstract wording ("diminishing returns"); per-benchmark results with SWE-bench Verified and Terminal-Bench; label exploratory; require an equal-token single-agent baseline | blocking |
| S2 | `a1` Approaches, `a4` finding 7: "+90%", "15 times more tokens than a chat" | No equal budget; baseline is a chat, not one agent | State the budget beside +90%; give the multiple against one agent | major |
| S3 | `a1` finding 6: "An informed human… yields a lot" | The 30 to 52% comes from a simulated user | Write "a simulated user"; keep the human case open; read Magentic-UI's 12-user study, the human–AI meta-analysis, "When Should AI Agents Ask?" | blocking |
| S4 | `README` cross-cut 2, `a1` findings 2 and 4, `a6` finding 1: "Consensus… durable state lives in versioned files" | One vendor's design stated as consensus; parallel writers reported working; staleness of state files never assessed; Cursor removed its judge (2026-02-05) | "Vendor-reported practice"; add counter-examples and staleness as a risk; "durable" as hypothesis; dated sequence of Cursor designs | blocking |
| S5 | `a1` finding 5, `README` cross-cut 1: "dominant failures are semantic" (MAST) | Authors' taxonomy, no single-agent baseline | "The authors classify…"; note the missing baseline | major |
| S6 | `README` cross-cut 5, `a2` finding 6, `a8` finding 7: context files "do not significantly improve success, ~20% more cost: keep them minimal" | One study, v3 not re-read; null without power; Python repos possibly memorised; "minimal" unsupported (`a2` finding 3); counter-results exist | Version and minimum detectable effect; scope; read Lulla 2026-01-28 and "A Few Pages of Markdown"; drop or test "minimal" | major |
| S7 | `a2` finding 1, `README` cross-cut 1: degradation with length | 2024 models; a 2026 full-context baseline beats a memory system | Date each figure by model generation; add a recent full-context arm | major |
| S8 | `a2` finding 5: incremental updates beat rewriting | Periodic rebuild not compared | Add it as comparator; qualify | major |
| S9 | `a2` finding 11: "+5.5 to +9 points", "no model reaches 50%" | 48 instances, five 2024 models; no gain on supersession; cost on conflict-free inputs omitted | Print n and models; per-category results; say it is untested on project documents | major |
| S10 | `a2` finding 13, Tensions: "Temporal graphs handle dated facts better" | No measured effect of validity metadata; benchmark ranks swap | Design hypothesis, not a measured lever | blocking |
| S11 | `a2` finding 7: "Plain files reach 74% on LoCoMo" | An agent grepping raw transcripts, vendor figure, no full-history arm | Say so; it does not support curated files | major |
| S12 | `a2` finding 14, Tensions, `README` Gaps: "No benchmark… exists", "No controlled comparison" | Possibly superseded: EverMemBench, MemoryArena, RealMem, MemDerive, StateMemBench, ARE-bench, GateMem, GroupMemBench, ClawMark, CEO-Bench, MemoryCode, BEAM, VibeMemBench, MemDev-Bench | Read them; restate each gap as a search-based absence with the queries logged | blocking |
| S13 | `a6` finding 5: resets removed with Opus 4.5 | The two Anthropic posts disagree for Opus 4.5 | Record both in Tensions; add a continuous-compaction arm | major |
| S14 | `a7` finding 3: METR 19% slower, perception gap | METR marks the page out of date; 16 developers, early-2025 tools; other sources are self-reports | Scope to that trial and tool generation | major |
| S15 | `a6` finding 6: METR horizons; "the useful structure is the one that verifies" | Series no longer updated, no intervals; no source tests verification against its absence | Date by last update with intervals; state the conclusion as hypothesis | blocking |
| S16 | `a7` finding 2: "recommends SWE-bench Pro" | OpenAI audit (2026-07-08) and Epoch "Flawed" rating postdate it | Read the primary pages; date or drop | major |
| S17 | `a7` finding 8: "38% on τ-bench for an agent that does nothing" | Airline subset only (6% on retail) | Name the subset | minor |
| S18 | `README` Gaps, `a7` finding 2: GDPval only for non-code work | Non-software field experiments missing (Jagged Technological Frontier; a 7,137-worker study) | Read and register; state the inclusion rule | major |
| S19 | `a9` S1 and finding 2 (CaMeL) | Trust labels may not survive delegation between agents | Read "Can CaMeLs Talk?" (2026-10-05); state the rule at each boundary | major |
