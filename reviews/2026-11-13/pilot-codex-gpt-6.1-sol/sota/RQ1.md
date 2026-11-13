# RQ1 — Efficient human–agent work across project sessions

Evidence cutoff and review date: 2026-11-13. RQ1 is the single core question defined in framing.md. Citation keys resolve to sources.md; all cited sources were read. Evidence levels follow that register.

## Answer and strength of evidence

The most defensible starting point is a small, inspectable project state, evidence-bearing handoffs, explicit treatment of requirement changes, and verification against the actual deliverable. Add agents selectively when tasks can be separated and integrated cheaply. This is a **review recommendation**, supported by mechanism-level studies and engineering reports, rather than a demonstrated optimum for a part-time owner. The read literature does not establish net owner-time savings for this complete workflow over months. [handoff, reqmem, progress, scaling, kolab]

## Findings

### F1 — Measure accepted work and total effort; perceived speed is insufficient

METR's 2025-07-10 independent RCT report covers 16 experienced developers completing 246 tasks in familiar repositories: AI access increased completion time by 19%, although participants believed it helped. On 2026-02-24, METR reported later estimates suggesting faster work, but warned that developer/task selection and concurrent-agent time measurement made the magnitude unreliable. Its 2026-05-11 convenience survey of 349 technical workers reports median perceived value multipliers of 1.4–2, explicitly without causal validation. These are distinct, dated observations. [metr25, metr26, metr-survey26]

The working paper dated 2025-02-01–2025-02-28 reports a preferred treatment-on-treated estimate of 26.08% more completed tasks across 4,867 developers in three company-run trials. **Vendor-linked evidence:** Microsoft-affiliated coauthors and company-run experiments; the tool supplied coding completions. This measures a different population, intervention, and outcome from METR's completion-time study. The historical 2024-05-09 meta-analysis preprint also finds combined systems better than humans on average but below the better individual partner; its experiments precede current agents. Neither result establishes a universal project-productivity multiplier. [field25, metr25, human-meta24]

**Implication, proposed:** measure owner briefing, review, correction, integration, state-maintenance, and restart minutes alongside accepted outputs. Preserve quality and task mix when comparing workflows; report agent spend and elapsed time separately. Evidence supports the need for careful measurement more strongly than it supports any expected percentage saving for this owner. [metr25, metr26, metr-survey26, field25]

### F2 — Memory requires temporal updating and evidence access, beyond longer context

The ICLR paper and 2025-03-04 author version of LongMemEval evaluate 500 questions covering extraction, multi-session and temporal reasoning, knowledge updates, and abstention. They separate indexing, retrieval, and reading; full-history reading can perform worse than evidence-only reading. Compression into isolated facts can lose useful context. MemoryAgentBench's 2025-07-07 preprint incrementally supplies information and tests retrieval, learning, global understanding, and conflict resolution: its tested methods have different strengths, with multi-hop conflict accuracy at most 6% in the main comparison. These are dated benchmark results, not current product rankings. [lme, mab]

The 2026-11-09 SoMem preprint uses editable topic documents linked to immutable source records, with code validating references and deriving access views. **Industry-affiliated research claim:** the City University of Hong Kong/Tencent authors report that removing source access lowers LoCoMo accuracy from 88.96% to 80.32%. Individual derived views and the small persistent core do not show clear overall gains in that ablation. It uses frozen memories and LLM judges without systematic human calibration, and does not establish sustained task-execution efficiency. [somem]

**Implication, proposed:** retain recoverable original evidence, a concise current-state view, and links between them. Test retrieval and updating separately; do not assume a graph, a larger context window, or more elaborate organization is necessary for every project. [lme, mab, somem]

### F3 — Handoffs reduce rediscovery, but the best format depends on the successor

Handoff Debt, dated 2026-06-01, holds repository checkpoints fixed and varies the context given to a successor across 75 source issues and 181 handoff points. Across three successor models, context-bearing handoffs reduce median agent events by 20–59%; solved-rate effects are less consistent. Raw traces sometimes outperform notes, and some note conditions slightly hurt unresolved-task success. Thus it supports transferring predecessor context, not universal superiority of a structured summary. Its coding runtime, selected tasks, and limited repeated runs constrain transfer to human projects. [handoff]

**Implication, proposed:** leave a bounded restart note with objective, changed artifacts, last checks and results, failed attempts, unresolved assumptions, and next action; link to the trace for details. Treat predecessor interpretations as claims to verify. Keep raw records available without forcing every future session to reread them. Whether this saves the owner's own time remains a later evaluation target. [handoff, lme, somem]

### F4 — Recovering the current requirement state and implementing it are separate problems

**Industry-affiliated preprint claim:** the 2026-11-05 ReqMemBench study includes Upwork/Scale AI authors. On 37 executable targets from seven projects across six model–harness configurations, mean complete delivery is 4.95% with full history and 2.70% with the paper's filtered history. Supplying correct target requirements raises it to 8.11%, still low. The study separates build, target-change, and regression checks. These small, specific subsets do not estimate failure rates for all projects. [reqmem]

InterruptBench, dated 2026-04-01, distinguishes additions, revisions, and retractions in web tasks with persistent environmental state. Updates can improve outcomes and add token cost; its no-update baseline lacks necessary final information. It therefore does not prove that interruption beats giving the full correct specification initially, nor that revised instructions undo earlier actions. [interrupt]

**Implication, proposed:** record each requirement's scope, source, effective time, authority, status, and supersession links. For conflicts, distinguish changed facts from corrections and unresolved disagreement; recency alone should not decide authority. Reassess dependent work and verify the resulting artifact. This proposed authority policy extends beyond the benchmarks' update rules and remains unvalidated here. [reqmem, mab, interrupt]

### F5 — Progress should be attached to current verification evidence

The peer-reviewed Progress Drift paper, in the 2026-11-06–2026-11-10 proceedings, evaluates 1,280 tasks across coding, web research, and replication. With shared model/tool budgets, Progress Ledger raises progress-claim accuracy from 80.6% to 89.7% and lowers false completion from 12.7% to 6.9% versus its strongest non-ledger comparator. Evidence pointers and retention of unresolved states matter in ablations. The authors caution that instrumentation can miss evidence, reporting adds costs, and user studies are needed to show better human oversight. [progress]

**Implication, proposed:** distinguish attempted, checked, accepted, blocked, and superseded states. Attach the artifact and applicable check to material completion claims; a later edit invalidates an earlier check when relevant. Sample the evidence itself, because a filled-out ledger is not proof of correctness. [progress, reqmem]

### F6 — Delegate according to task dependencies and integration cost

**Vendor-affiliated preprint claim:** Google's 2026-04-08 scaling paper compares 260 configurations across six benchmarks, five architectures, and three model families. Reported relative changes range from +80.8% on decomposable financial reasoning to −70.0% on sequential planning. Architecture, tools, and task structure matter; coding subsets are small, prompts are not individually optimized, and dataset-level statistical inference is limited. Its fitted thresholds should not become universal deployment rules. [scaling]

**Vendor claim, dated 2025-06-13:** Anthropic reports a 90.2% improvement over its single-agent comparator on an internal research evaluation, while reporting multi-agent token consumption around 15 times chat. The gain is not a percentage-point accuracy difference, and the token denominator is chat, not the single-agent comparator. Its instructions specify task boundaries, output formats, tools, and source requirements. The internal comparison does not isolate topology from additional compute. [anthropic-research25]

**Implication, proposed:** start with one coordinating agent. Delegate bounded independent investigations or checks only when evidence can be returned and integrated with little owner effort. Give each role an output contract, authority boundary, dependency list, and budget; avoid having every worker rewrite shared decisions. The single-coordinator default is a low-overhead choice for this situation, not a benchmark-established optimum. [scaling, anthropic-research25, kolab]

### F7 — Judge continuity and future change, not only the latest checkpoint

SlopCodeBench's 2026-05-07 version evaluates 36 problems and 196 checkpoints in which agents extend their own code. Structural erosion rises in 77% of trajectories and verbosity in 75.5%. Quality-aware prompts improve initial quality but do not stop subsequent degradation. These operational code metrics and the Python-only evaluation do not establish equivalent decay in writing or research projects. [slop]

Kolab, dated 2026-10-15, records 50 professionals across 40 occupations in two one-hour sessions each. Workflow branching is associated with lower collaboration ratings; this is observational, not proof that parallel work causes dissatisfaction. Frontier models also struggle to recover human judgments reliably from workflows. The study captures real professional use, but not months of owner availability gaps. [kolab]

**Implication, proposed:** periodically check that previously accepted constraints remain satisfied and that new work remains maintainable. Retain owner acceptance against a concrete rubric; use agent review to gather evidence rather than assuming it reproduces the owner's judgment. Transfer from code quality to general project upkeep is a hypothesis. [slop, kolab, reqmem]

### F8 — Harness practices can become stale as models and tasks change

**Vendor reports:** on 2025-11-26, Anthropic describes incremental features, progress files, version history, and explicit end-to-end checks to bridge sessions. On 2026-03-24, it reports removing explicit resets when changing from Sonnet 4.5 to Opus 4.5, using compaction instead, while adding planner/generator/evaluator roles and sprint contracts. One showcased full harness costs $200 and runs six hours versus $9 and 20 minutes for the solo comparator; the quality comparison is not compute-matched. These reports support examining the surrounding workflow but do not establish a universally necessary architecture. [anthropic-harness25, anthropic-harness26]

**Implication, proposed:** retain the project artifacts while revisiting orchestration choices after a model/tool change. Keep a simple baseline and remove process whose measured value does not cover its maintenance cost. [anthropic-harness25, anthropic-harness26, scaling]

## Contradictions and boundary conditions retained

| Tension | Dated versions retained | Interpretation for this review |
| --- | --- | --- |
| AI speeds work up versus slows it down | The 2025-02-01–2025-02-28 company-trial paper reports more completed tasks; METR's 2025-07-10 study reports longer task times; its 2026-02-24 update suggests possible later speedup with weak identification. | Different estimands, users, tasks, and tools prevent a pooled universal effect. Keep both directions and the update's uncertainty. [field25, metr25, metr26] |
| More or shorter context | The 2025-03-04 LongMemEval text supports targeted evidence; the 2026-06-01 handoff study sometimes favors raw traces; the 2026-11-05 takeover study's filter performs worse than full history. | Selective context is useful only when it preserves the information required by the task; compression is a choice to test. [lme, handoff, reqmem] |
| Multi-agent gains versus coordination losses | Anthropic's 2025-06-13 internal report favors its research team; the 2026-04-08 scaling preprint reports both positive and negative outcomes. | Budgets, dependencies, and benchmark settings differ. Treat parallelism as conditional, and measure integration. [anthropic-research25, scaling] |
| Reset versus compact | The 2025-11-26 harness report says compaction alone is insufficient in its setup; the 2026-03-24 report removes resets with a different model. | Preserve both vendor observations; model and harness changed, so this is not an isolated causal test of resets. [anthropic-harness25, anthropic-harness26] |

## What is still unknown

Within this read corpus, no study jointly tests a part-time owner, weeks or months of sessions, evolving conflicting evidence, multiple roles, and net owner-time savings after maintaining state. The nearest studies isolate handoff effort, requirement delivery, reporting faithfulness, professional interaction, or productivity under other conditions. This is a bounded evidence-gap judgment, not a claim that no relevant work exists anywhere. [handoff, reqmem, progress, kolab, metr26]

Consequently, the review supports trying a minimal, reversible coordination practice and measuring its overhead. It does not support buying a particular memory product, prescribing a fixed team size, or claiming a proven project-efficiency gain. The later evaluation should stress cold restarts, superseded decisions, unresolved disagreements, failed verification, and a genuine requirement change while holding acceptance criteria explicit. [mab, handoff, reqmem, progress, scaling]
