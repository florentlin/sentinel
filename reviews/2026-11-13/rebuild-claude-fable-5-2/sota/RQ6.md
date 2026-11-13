# RQ6 (secondary): Which benchmarks and metrics evaluate agents on long, multi-session, multi-actor work, and what are their validity limits?

Status on 2026-11-13: supported that no benchmark covers many sessions, several people and changing information together, and that automated scores run above accepted work [metr2026thlimits, mazeika2025rli, patwardhan2025gdpval, metr2026mergeable, zhu2025abc].

A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, for example the survey finding of [du2026memorysurvey]; re-check it against the PDF before reuse.

## Short answer

- Benchmarks exist for each project property taken alone: memory across sessions, changed facts, colleagues, long tasks [wu2024longmemeval, stale2026, xu2024agentcompany, kwa2025horizon].
- None combines them, and the large benchmarks of real work leave out team work and interaction [mazeika2025rli, patwardhan2025gdpval].
- Scores are fragile: an audit finds validity flaws in most agent benchmarks, cost is often unreported, and automated grading runs above human acceptance [zhu2025abc, kapoor2024agents, metr2026mergeable].

## Findings

### What exists, by project property

- F6.1 Memory across sessions: LongMemEval (ICLR 2025, first posted 2024-10-14; 500 questions, histories of about 115,000 tokens or of 500 sessions) and LoCoMo (ACL 2024, first posted 2024-02-27; conversations of up to 35 sessions) test recall and reasoning over chat histories [wu2024longmemeval, maharana2024locomo].
- F6.2 Memory inside agent work: MemoryAgentBench (first posted 2025-07-07, version 4 of 2026-06-28) scores four competencies including selective forgetting; MemoryArena (ICML 2026, first posted 2026-02-18) makes later sessions depend on earlier ones; VibeMemBench (2026-09-20) runs the same coding tasks with memory on and off [hu2025memoryagentbench, he2026memoryarena, vibemembench2026].
- F6.3 Changed facts: STALE (2026-05-07) separates stating the valid fact, rejecting an outdated premise and adapting behaviour; HaluMem (2025-11-05) scores extraction, updating and answering separately instead of the final answer only [stale2026, halumem2025].
- F6.4 Other actors: TheAgentCompany (NeurIPS 2025, first posted 2024-12-18) simulates a company with tools and simulated colleagues and scores by checkpoints (best completion 30.3%); τ-bench (ICLR 2025, first posted 2024-06-17) simulates a user and a policy to follow [xu2024agentcompany, yao2024taubench].
- F6.5 Long real tasks: SWE-Bench Pro (ICML 2026, first posted 2025-09-21, version 2 of 2025-11-14; 1,865 tasks from 41 repositories) reports success "below 45%" on its public set and at most 17.8% on its commercial set; the Remote Labor Index (2025-10-30) has human judges score whole freelance projects (best 2.5%); GDPval (ICLR 2026, first posted 2025-10-05) compares one-shot deliverables with those of experts [deng2025swebenchpro, mazeika2025rli, patwardhan2025gdpval].
- F6.6 Task length: the time-horizon measure (NeurIPS 2025, first posted 2025-03-18) rates models by the human time of the tasks they complete at a given success rate [kwa2025horizon].

### What is missing

- F6.7 The freelance benchmark leaves out "projects requiring interaction with the client" and team work; the expert-task benchmark is "one-shot, not interactive" and leaves out "communication between individuals"; the time-horizon suite has no multi-turn work with people; the long-task coding benchmark lists collaborative scenarios as future work [mazeika2025rli, patwardhan2025gdpval, metr2026thlimits, deng2025swebenchpro].
- F6.8 Persistent state is evaluated through answer quality; a survey of 2026-06-29 proposes scoring "state mutation and recovery obligations rather than answer quality alone" [ding2026alwayson].
- F6.9 †A survey of 2026-03-08 finds no standard evaluation harness for agent memory and little reporting of efficiency [du2026memorysurvey].

### Validity limits

- F6.10 Audit of agent benchmarks (NeurIPS 2025, Datasets and Benchmarks track, first posted 2025-07-03): of 10 benchmarks, 7 have task-validity flaws, 7 have outcome-validity flaws and all 10 have reporting gaps; errors reach "up to 100% in relative terms"; in one benchmark "a trivial agent that returns empty responses is considered successful on intentionally impossible tasks" and scores 38%; the authors provide a checklist [zhu2025abc].
- F6.11 Cost (TMLR 2025, first posted 2024-07-01): "For substantially similar accuracy, the cost can differ by almost two orders of magnitude"; complex agent designs did not beat simple baselines on one coding benchmark; 7 of 17 benchmarks had no held-out set; recommended: "cost-controlled comparisons, separating model and downstream evaluation, preventing shortcuts using appropriate hold-outs, and greater standardization" [kapoor2024agents].
- F6.12 Automated scoring runs above human acceptance: test-based pass rates sit about 24.2 percentage points above maintainers' merge rates (2026-03-10); an automated grader agrees with experts in 66% of cases against 71% between experts (2025-10-05); for whole projects the authors judge automated grading infeasible and report that human judges agree in 94.4% of cases (2025-10-30) [metr2026mergeable, patwardhan2025gdpval, mazeika2025rli].
- F6.13 The wording of the task changes the score (version 2 of 2025-11-14): without human-written requirements and interface descriptions one model solves 8.40% instead of 25.9% of the same tasks [deng2025swebenchpro].
- F6.14 Single runs hide unreliability: in one domain single-trial success is 61.2% and success on all of 8 trials is below 25% (2024-06-17); in a long simulation five runs of one model average 2,217.93 USD with a worst run at 476.00 USD (2025-02-20) [yao2024taubench, backlund2025vending].
- F6.15 Recall benchmarks saturate before agent work does (first posted 2026-02-18): agents near the ceiling on LoCoMo "perform poorly" on interdependent multi-session tasks [he2026memoryarena].
- F6.16 Vendor claim (Zep, 2025-05-06): LoCoMo conversations fit in a context window, one question category is unusable, the data has annotation errors, and there are no knowledge-update questions [zep2025mem0reply].

### Metrics a small POC can reuse

- F6.17 Success on tasks that depend on earlier sessions, as in the interdependent-session benchmark [he2026memoryarena].
- F6.18 Share of answers that use a superseded fact and share of outdated premises rejected, as in the staleness benchmark [stale2026].
- F6.19 Success on all of k repeated runs, next to single-run success [yao2024taubench].
- F6.20 Cost per accepted result in USD, next to accuracy [kapoor2024agents].
- F6.21 Gap between automated checks and human acceptance, in percentage points [metr2026mergeable].
- F6.22 Human minutes for review and fixes, counted inside the time and cost comparison [patwardhan2025gdpval].

## Contradictions (both versions kept, dated)

- C6.1 One benchmark, several figures: the abstract of version 2 (2025-11-14) says "below 45%", one table gives 41.8% and two others 25.9% for the same model and set, and the conclusion says 23% [deng2025swebenchpro].
- C6.2 Near parity against near zero: 47.6% wins or ties against experts on one-shot tasks (2025-10-05) against 2.5% of whole projects delivered acceptably (2025-10-30); the second paper states that the first does not measure end-to-end automation [patwardhan2025gdpval, mazeika2025rli].
- C6.3 A reliability benchmark with a scoring flaw: the pass^k results (2024-06-17) against the audit showing that an agent returning nothing scores 38% on part of the same benchmark (2025-07-03) [yao2024taubench, zhu2025abc].
- C6.4 Memory scores: leading LoCoMo results according to a vendor claim (2025-04-28) against †averages of 21.1 to 24.0 for vendor memory systems on an independent benchmark (version 4 of 2026-06-28) [chhikara2025mem0, hu2025memoryagentbench].

## Gaps

- No benchmark was found that follows one project across sessions with several human roles and changing requirements; each property is tested alone [he2026memoryarena, stale2026, xu2024agentcompany].
- Human time is reported by one benchmark among those read, and as self-reported task times [patwardhan2025gdpval].
- Colleagues and users in these benchmarks are simulated by a language model, not played by people [xu2024agentcompany, yao2024taubench].
