# RQ1 — Efficient human–agent work across project sessions

Review cutoff: 2026-11-13. Source keys resolve to [the source register](../sources.md). Findings F1–F6 distinguish reported evidence from this review's inferences.

**Answer.** A defensible starting candidate is a small, inspectable project record, bounded assignments, and acceptance checks against both current and inherited requirements. Add retrieval, automation, or additional agents only when a controlled comparison shows a benefit after maintenance and review costs. This is a synthesis to test, not a demonstrated universal optimum for part-time owners. [harness-2025, context-files, memoryarena, scaling, arebench]

## F1 — Measure accepted work and human effort, not apparent acceleration

The independent METR randomized study, version dated 2025-07-12, assigned 246 real repository tasks among 16 experienced developers to AI-allowed or AI-disallowed conditions. AI access increased completion time by 19%, despite participants believing it helped. The measure included developers' implementation time before and after review. This is causal evidence for that population and tool setting, not all project work or current agents. [metr-rct]

The 2026-02-24 follow-up reports estimates pointing toward speedup: 18% less time for returning developers and 4% less for new recruits, with intervals spanning no effect. METR explicitly judges the evidence unreliable for estimating current uplift because participation, task selection, and concurrent-agent time accounting changed. Preserve this alongside the earlier slowdown; it neither establishes a clean reversal nor licenses treating the earlier estimate as timeless. [metr-update]

Outside coding, the peer-reviewed P&G experiment published 2026-06-12 found that individuals with AI achieved proposal quality comparable to teams without AI. It studied a one-day innovation workshop, rather than repeated autonomous project execution. This establishes a different favorable setting, not a pooled effect that cancels METR's result. [teammate]

**Inference:** Compare owner effort, completion, quality, and elapsed time separately. Faster generation is insufficient evidence of a cheaper accepted project outcome. [metr-rct, metr-update, teammate]

## F2 — Remembering facts and successfully continuing work are different tests

| Evidence | Contribution | Boundary |
| --- | --- | --- |
| LongMemEval, peer-reviewed paper accessed 2026-11-13 | Evaluates extraction, cross-session reasoning, knowledge updates, temporal reasoning, and abstention through 500 questions. Separates indexing, retrieval, and reading. [longmemeval] | Primarily conversational QA; its historical model results are not a current product comparison or a measure of delivered project work. [longmemeval] |
| RealMem, 2026-01-11 | Uses over 2,000 synthesized cross-session dialogues across eleven project scenarios, including dynamic updating and proactive alignment. [realmem] | Simulated dialogue and LLM judging, not observed months-long collaborations; the generation setup differs from an agent changing real artifacts. [realmem] |
| MemoryArena v2, 2026-09-17 | Couples memory with actions and feedback across dependent subtasks. External memory is not uniformly better than long context; benefits vary by setting and dependency depth. [memoryarena] | Curated tasks do not establish the best memory system for one owner's projects. [memoryarena] |

MemoryArena also finds situations where retrieval preserves precise earlier details better than heavier consolidation. LongMemEval identifies information loss from summary/fact representations and temporal-query challenges. Together they motivate evaluating whether the right evidence survives and is used correctly, rather than selecting memory by recall score alone. [memoryarena, longmemeval]

**Inference:** Include resumption, changed decisions, historical queries, missing information, and downstream action correctness in acceptance probes. Treat memory retrieval failure and failure to use retrieved evidence as separate diagnoses. [longmemeval, realmem, memoryarena]

## F3 — External state is promising; excess context and maintenance can erase its value

Anthropic's 2025-11-26 engineering account describes feature lists, progress notes, version history, incremental work, and tests at session boundaries. **Vendor claim:** these artifacts reduced repeated reconstruction and premature completion in web-app examples. There is no independent owner-time estimate in this account. [harness-2025]

Counterevidence dated 2026-09-29 comes from the revised context-file study: across its Python coding evaluations, repository instruction files increased inference costs by over 20% on average without a general task-success improvement. Developer-written and generated files had small success differences that were not statistically significant. This tests repository instructions, not the same intervention as a current project handoff; nevertheless it challenges the assumption that adding documentation automatically helps. [context-files]

The 2026-03-24 Anthropic account also changes its recipe: later models allowed removal of context resets and sprint structures, with evaluator value depending on task difficulty. **Vendor claim:** some scaffolding became overhead as model capability improved. Thus the 2025-11-26 artifact pattern should not become an immutable orchestration prescription. [harness-2025, harness-2026]

CompactionBench, read on 2026-11-13, studies repeated context compression in evolving codebases. **Vendor-affiliated preprint result:** its main table reports 77.95% accuracy with APEC versus 69.29% for Sync-H, and average costs of USD 16.37 versus USD 21.93. Other baselines are cheaper or faster on individual measures. This supports joint quality/cost evaluation, not a recommendation to build a custom compactor for a part-time owner. [compaction]

**Inference:** Keep authoritative records accessible, but supply a concise, task-relevant view. Distinguish rules, current state, and archival evidence; measure upkeep and periodically remove mechanisms that no longer pay for themselves. [context-files, harness-2026, compaction]

## F4 — Time and provenance help represent change; authority still needs a policy

Zep's 2025-01-20 architecture stores source episodes and derived facts, separates event time from ingestion time, and retains validity intervals. **Vendor-authored design:** it uses an LLM to detect contradictions and prioritizes newly ingested information when invalidating edges. The paper explicitly says source-traceability links were not directly tested in its experiments. This is an implementable representation, not proof of correct resolution of competing stakeholder claims. [zep]

**Proposed policy, not a proven intervention:** distinguish a later effective decision from a correction of an earlier assertion and from an unresolved disagreement. Retain each claim's source, author/role, recorded date, applicable dates, status, and supersession link. Only an authorized decision should change accepted project commitments; an unresolved conflict should remain visible. This extends temporal representation to project accountability and requires testing. [zep, longmemeval, realmem]

**Illustrative scenario:** a sponsor-approved deadline of 2026-12-01 and an engineer's estimate of 2026-12-15 describe different commitments, not an automatic overwrite. A later sponsor approval can supersede the deadline while retaining its history. This invented example motivates current-state, historical-state, and authority-sensitive probes; it is not a reported experiment. [zep, realmem]

## F5 — Extra roles and agents help only under suitable task structure

The final MAST paper, accessed 2026-11-13, analyzes 1,642 traces and classifies 14 failure modes involving system design, inter-agent alignment, and verification. Its taxonomy helps diagnose missing information and unsuccessful coordination; it does not prove that assigning more role names fixes them. Most large-scale labels use a calibrated model annotator. [mast]

The scaling preprint's 2026-04-08 revision evaluates 260 configurations across six benchmarks. **Vendor-affiliated research:** centralized coordination improves Finance Agent performance by 80.8% relative to its single-agent baseline, whereas all tested multi-agent arrangements worsen PlanCraft performance by approximately 39–70%. These are task-specific benchmark effects, not human-hours saved; the paper also limits cross-domain prediction. [scaling]

Human process can introduce overhead too. The 2026-04-09 Microsoft-authored study of 388 retailer employees associates a mandatory joint-use protocol with lower document quality and production. **Vendor-authored research, low causal confidence:** time-of-day confounding, attrition, and grader sensitivity limit interpretation. Its separate training intervention has no statistically significant effect on the primary continuous quality outcome, despite a favorable secondary threshold result. [scaffolding]

**Inference:** Start with one coordinating context and assign separate work only where outputs can be reconciled. Specify ownership, inputs, dependencies, acceptance evidence, and integration responsibility. Human roles may remain useful without instantiating a permanent agent for every role. [mast, scaling, scaffolding]

## F6 — Verification must include inherited obligations and final state

ARE-bench, released 2026-11-10, uses 75 tasks from real research sessions with in-progress workspaces. For identical outputs from three evaluated models, adding historical and workspace requirements lowers roughly 69% success under narrower checks to about 40%, 32%, and 28%. The best overall strict success is 66.2%. These are rubric-based, model-judged results with reported judge sensitivity, not the probability that an entire long project will succeed. [arebench]

Microsoft's 2026-05-19 STATE-Bench description combines final-state assertions, process judging, cost, user experience, and repeated-run reliability. **Vendor description:** `pass^5` measures tasks passing all five runs. Its reported no-memory baseline does not establish that memory improves reliability; that needs an actual comparison. [statebench]

**Inference:** Preserve acceptance conditions across sessions, inspect the resulting artifacts or environment, and record evidence before accepting work. Use deterministic checks where applicable and calibrated human judgment for subjective criteria. Evaluate the reviewer as well as the worker. [arebench, statebench, mast]

## What this evidence does and does not settle

The reviewed evidence supports testing selective state retention, task-dependent coordination, and explicit verification together. It does not establish their combined effect on a part-time owner's total effort: productivity studies, memory benchmarks, and engineering demonstrations measure different interventions and endpoints. A universal best agent count, record format, or memory product cannot be inferred from this corpus. [metr-rct, teammate, memoryarena, scaling, harness-2026]

The main unresolved issue is whether avoided reconstruction and correction exceed setup, maintenance, and oversight costs over repeated interruptions. Treat the proposed workflow and the hypotheses in [the cross-cutting synthesis](README.md) as candidates for a later local evaluation, not already validated practice. [metr-update, context-files, compaction, scaffolding]
