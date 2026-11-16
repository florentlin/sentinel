# Rebuild critiques applied to ours

Date: 2026-11-16 · Reviewed: tag `framing-2026-11-12` (`0-framing/`, `1-state-of-the-art/` without `notes/`) · Input: the round 1 and 2 critic reports of the three rebuilds ([stage 2a plan](../2026-11-13/stage-2a-plan.md), [replicate plan](../2026-11-13/fable-replicate-plan.md))

Of 317 critic points, about 97 apply to our framing or state of the art; merged, they give the 28 rows below. Each was checked against our text; the external sources the critics cite were not read, so each "Register" or "Read" action is a lead for the state-of-the-art rerun, not a finding.

Triage (owner, 2026-11-16): every row accepted, M2 in part; M1 to M9 are applied by [decision 0009](../../decisions/0009-critique-triage.md), S1 to S19 are the work list of the state-of-the-art rerun.

Raised by: F = Fable rebuild, R = Fable replicate, C = Codex rebuild. Severity: the highest any critic gave.

## Framing and method

| # | Our text | Problem | Change | By | Severity |
|---|---|---|---|---|---|
| M1 | `methodology.md` Decision rule: "stays when it improves quality or lowers cost"; `a4` "at equal quality" | Keeps a component that cuts cost and loses quality (`a4` finding 7: −47 to −55% cost, −10 to −12 points); no trade between time and money; "equal" undefined; no "below the smallest worthwhile difference" outcome | Quality non-inferiority margin first, then cost; a rule converting or separating money and human minutes; overlay set-up and upkeep in the cost; distinct outcomes for "no evidence" and "negligible" | F R C | blocking |
| M2 | `methodology.md` Results: human interventions only | No human minutes (review, rework, upkeep), no project-level endpoint, no retained understanding, no cost of repeated preference corrections | Add human minutes with upkeep, one project-level endpoint over a minimum period, a seeded-defect check, corrections per session | F C | major |
| M3 | `methodology.md` Results: time per session | No rule for failed, abandoned or unfinished tasks | Define timeout and censoring; report completion within a fixed horizon beside time | C | major |
| M4 | `methodology.md` Configurations: reference = bare harness | No ordinary-practice arm | Add a reference with a short hand-written `AGENTS.md` and versioned notes; give a feature table per arm | C | major |
| M5 | `methodology.md` Comparison: paired differences, bootstrap over tasks | Tasks of one project share artifacts and memory: not exchangeable | Name the unit: independent episode replays for mechanisms, whole episodes for project outcomes, or call the latter exploratory | C | major |
| M6 | `methodology.md` Grading: "Automatic checks first: tests" | Tests under-constrain behaviour; about half of test-passing changes are not mergeable | Blind acceptance review of a sample of passing runs; report test-pass and acceptance apart | R | major |
| M7 | `methodology.md` Testbed: scripted user | A simulator moves scores by up to 9 points (tau-bench) | State the limit; calibrate on a few runs with a real human | F | major |
| M8 | `glossary.md` Session: "one run… with one context" | Fails for compaction, sub-agents, parallel people | Define it by an observable event (a new context window without the earlier transcript); separate the human sitting from the agent run | F | major |
| M9 | `methodology.md` evidence levels; `sources.md` | Workshop papers rated A and B; trials and single preprints share B; one organisation counted several times (METR); version read mixed with publication date; vendor ties unmarked (kim, teambench, cattan, hong, MAST, mozannar) | One written rule for workshops and vendor marks; design strength and organisation as separate fields; version read and date apart; recompute the totals in `README.md` | F R C | major |

## State of the art

| # | Our text | Problem | Change | By | Severity |
|---|---|---|---|---|---|
| S1 | `README` cross-cut 3, `a1` finding 1, `a6` finding 7: 45% rule, "+81% on decomposable tasks" (kim-2025-scaling) | Preprint cited while the Nature version (260 configurations) is registered; rule from a non-significant coefficient, broken by the paper's own means; software rows omitted; not compute-matched | Read and name the version; abstract wording ("diminishing returns"); per-benchmark results with SWE-bench Verified and Terminal-Bench; label exploratory; require an equal-token single-agent baseline | F R C | blocking |
| S2 | `a1` Approaches, `a4` finding 7: "+90%", "15 times more tokens than a chat" | No equal budget; baseline is a chat, not one agent | State the budget beside +90%; give the multiple against one agent | R | major |
| S3 | `a1` finding 6: "An informed human… yields a lot" | The 30 to 52% comes from a simulated user | Write "a simulated user"; keep the human case open; read Magentic-UI's 12-user study, the human–AI meta-analysis, "When Should AI Agents Ask?" | F R C | blocking |
| S4 | `README` cross-cut 2, `a1` findings 2 and 4, `a6` finding 1: "Consensus… durable state lives in versioned files" | One vendor's design stated as consensus; parallel writers reported working; staleness of state files never assessed; Cursor removed its judge (2026-02-05) | "Vendor-reported practice"; add counter-examples and staleness as a risk; "durable" as hypothesis; dated sequence of Cursor designs | F R | blocking |
| S5 | `a1` finding 5, `README` cross-cut 1: "dominant failures are semantic" (MAST) | Authors' taxonomy, no single-agent baseline | "The authors classify…"; note the missing baseline | R | major |
| S6 | `README` cross-cut 5, `a2` finding 6, `a8` finding 7: context files "do not significantly improve success, ~20% more cost: keep them minimal" | One study, v3 not re-read; null without power; Python repos possibly memorised; "minimal" unsupported (`a2` finding 3); counter-results exist | Version and minimum detectable effect; scope; read Lulla 2026-01-28 and "A Few Pages of Markdown"; drop or test "minimal" | F R C | major |
| S7 | `a2` finding 1, `README` cross-cut 1: degradation with length | 2024 models; a 2026 full-context baseline beats a memory system | Date each figure by model generation; add a recent full-context arm | R | major |
| S8 | `a2` finding 5: incremental updates beat rewriting | Periodic rebuild not compared | Add it as comparator; qualify | C | major |
| S9 | `a2` finding 11: "+5.5 to +9 points", "no model reaches 50%" | 48 instances, five 2024 models; no gain on supersession; cost on conflict-free inputs omitted | Print n and models; per-category results; say it is untested on project documents | R | major |
| S10 | `a2` finding 13, Tensions: "Temporal graphs handle dated facts better" | No measured effect of validity metadata; benchmark ranks swap | Design hypothesis, not a measured lever | R | blocking |
| S11 | `a2` finding 7: "Plain files reach 74% on LoCoMo" | An agent grepping raw transcripts, vendor figure, no full-history arm | Say so; it does not support curated files | F | major |
| S12 | `a2` finding 14, Tensions, `README` Gaps: "No benchmark… exists", "No controlled comparison" | Possibly superseded: EverMemBench, MemoryArena, RealMem, MemDerive, StateMemBench, ARE-bench, GateMem, GroupMemBench, ClawMark, CEO-Bench, MemoryCode, BEAM, VibeMemBench, MemDev-Bench | Read them; restate each gap as a search-based absence with the queries logged | F R C | blocking |
| S13 | `a6` finding 5: resets removed with Opus 4.5 | The two Anthropic posts disagree for Opus 4.5 | Record both in Tensions; add a continuous-compaction arm | R | major |
| S14 | `a7` finding 3: METR 19% slower, perception gap | METR marks the page out of date; 16 developers, early-2025 tools; other sources are self-reports | Scope to that trial and tool generation | F R | major |
| S15 | `a6` finding 6: METR horizons; "the useful structure is the one that verifies" | Series no longer updated, no intervals; no source tests verification against its absence | Date by last update with intervals; state the conclusion as hypothesis | F R | blocking |
| S16 | `a7` finding 2: "recommends SWE-bench Pro" | OpenAI audit (2026-07-08) and Epoch "Flawed" rating postdate it | Read the primary pages; date or drop | F | major |
| S17 | `a7` finding 8: "38% on τ-bench for an agent that does nothing" | Airline subset only (6% on retail) | Name the subset | F | minor |
| S18 | `README` Gaps, `a7` finding 2: GDPval only for non-code work | Non-software field experiments missing (Jagged Technological Frontier; a 7,137-worker study) | Read and register; state the inclusion rule | C | major |
| S19 | `a9` S1 and finding 2 (CaMeL) | Trust labels may not survive delegation between agents | Read "Can CaMeLs Talk?" (2026-10-05); state the rule at each boundary | C | major |

Our `README.md` states no hypotheses yet, so the critic points on the rebuilds' hypotheses do not apply.
