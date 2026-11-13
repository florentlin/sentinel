# State of the art: working with agents on continuing projects

Review cutoff: 2026-11-13. The single core question is developed in [RQ1](RQ1.md); evidence keys resolve to [sources.md](../sources.md). This synthesis connects findings F1–F6 across productivity, memory, coordination, and verification.

The strongest conclusion is conditional: assess agents by accepted outcomes and the owner's total effort, then test added structure against a simpler baseline. Favorable task-level collaboration results coexist with slowdown, coordination overhead, and context-maintenance costs in other settings. These findings cannot be reduced to one universal productivity percentage. [metr-rct, metr-update, teammate, scaling, context-files]

Three distinctions matter across the evidence: stored information versus correctly used information; current instructions versus inherited obligations; and more activity versus verified progress. MemoryArena tests action dependent on prior experience, ARE-bench tests continuation within existing work, and STATE-Bench describes final-state and repeatability checks. Their outcomes are complementary, not interchangeable scores. [memoryarena, arebench, statebench]

For a part-time owner, the following is a **proposed minimal operating pattern**, inferred from the evidence rather than validated as a package. [harness-2025, mast, context-files]

| Moment | Proposed practice | Evidence motivating the proposal |
| --- | --- | --- |
| Start/resume | Inspect a short current-state record: goal, active constraints, accepted decisions, artifact links, unresolved conflicts, and next bounded assignment. Preserve access to source history. | F2–F3: selective context and handoff mechanisms, with overhead counterevidence. [longmemeval, harness-2025, context-files] |
| New information | Record provenance and applicable time; distinguish update, correction, and disagreement before changing accepted state. | F4: temporal representation is available; authority-sensitive reconciliation remains a proposed extension. [zep, realmem] |
| Delegate | Give a bounded output, owner, dependencies, and acceptance conditions; parallelize only separable work. | F5: coordination has strongly task-dependent effects. [mast, scaling] |
| Close/handoff | Inspect artifacts against current and inherited requirements; record completion evidence, remaining issues, and next action. | F6: narrower acceptance checks can conceal missing obligations. [arebench, statebench] |
| Review the process | Count record maintenance, review, repair, and failed attempts; remove unhelpful scaffolding. | F1/F3/F5: human and agent overhead can offset benefits. [metr-update, context-files, harness-2026, scaffolding] |

The dated tensions remain open: the 2025-07-12 slowdown and 2026-02-24 uncertain speedup estimates concern changing tools and samples; the 2025-11-26 artifact guidance and 2026-09-29 context-file counterevidence concern different interventions. Neither pair warrants discarding one side. They motivate controlled local comparisons with explicit failure and cost accounting. [metr-rct, metr-update, harness-2025, context-files]

No study in the selected corpus directly validates this whole pattern for one part-time owner across months of changing, multi-role project work. Transfer from workshops, benchmarks, and vendor demonstrations remains an inference; the review therefore ends in falsifiable proposals rather than an implementation commitment. [teammate, realmem, memoryarena, harness-2026]

## Testable hypotheses for a later evaluation

The thresholds below are proposed practical targets, not observed effects. Use the definitions in [framing.md](../framing.md), matched packages, fixed model/tool versions and budgets, and repeated scenarios. A hypothesis fails its practical criterion if its target is missed or acceptance/serious-defect performance worsens. Report uncertainty; a small pilot may be inconclusive.

H1: Compared with ordinary chat/history reuse, a curated state record plus source links will reduce median owner resumption time by at least 25% across interrupted packages without lowering acceptance, including record-maintenance time in total effort. Basis: F2–F3. [longmemeval, harness-2025, context-files]

H2: Compared with overwriting a summary with the newest statement, provenance, applicable dates, and explicit conflict status will halve incorrect current-state actions on scenarios containing changed facts, delayed evidence, or stakeholder disagreement, while preserving historical-query accuracy. Basis: F2/F4; authority handling is an unvalidated extension. [zep, realmem, longmemeval]

H3: At equal total token budgets, adding a coordinator and bounded workers will improve accepted outputs per owner hour on separable assignments but not on tightly sequential assignments; test the interaction between task structure and agent configuration, including integration time. Basis: F5. [scaling, mast]

H4: Compared with checking only the latest request, an acceptance checklist covering inherited requirements and artifact state will halve missed-obligation defects, while keeping total owner effort per accepted package no more than 10% higher. Basis: F6. [arebench, statebench]

H5: Compared with automatic accumulation of repository/project instructions, retaining only current, nonredundant, task-relevant guidance will reduce model/tool cost by at least 15% without lowering acceptance; include pruning and maintenance effort in the human-cost comparison. Basis: F3/F5. [context-files, compaction, scaffolding]
