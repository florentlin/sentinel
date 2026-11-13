# State of the art: working efficiently with AI agents on projects

Cutoff and access date: 2026-11-13. Start with [the framing](../framing.md); detailed syntheses cover [project state](RQ1.md), [coordination](RQ2.md), [evaluation](RQ3.md), and [adoption](RQ4.md). Citation keys resolve in [sources.md](../sources.md); [search-log.md](../search-log.md) and [decisions.md](../decisions.md) document the review process.

**The review's practical inference is to start with one accountable workflow, inspectable project records, bounded delegation, and explicit acceptance checks.** Add memory machinery or parallel agents when a measured failure or delay justifies them. Existing work supports mechanisms and conditional improvements; it does not validate this complete arrangement for a part-time owner. In particular, better recall, more repository activity and successful checkpoint migration are different achievements. [M01, M12, C03, E04]

## What the evidence supports, and where it stops

| Question | Synthesis | Important boundary |
| --- | --- | --- |
| RQ1: What carries forward? | Maintain source history separately from the current working view, and distinguish factual evidence from action authority. This is an inference across memory, provenance and authorization research. [M04, M07, M10] | A memory benchmark or temporal schema does not establish that an agent acts on the right current information. [M05, M09] |
| RQ2: Who does what? | Use explicit output ownership, handoff conditions and integration responsibility. Additional workers are a conditional intervention. [C01, C03, C05] | Role names, extra conversation and simulated human approvals do not establish real-human project efficiency. [C08] |
| RQ3: What counts as improvement? | Measure accepted outcomes against total owner effort, with quality, reliability, elapsed time and cash reported separately. This is the proposed accounting response to inconsistent outcome measures. [E01, E03, E07, E12] | Activity and perceived speed are incomplete proxies; estimates depend on design, population and observation window. [E01, E04, E13] |
| RQ4: What should be adopted? | Reuse documented capabilities selectively and require a local break-even comparison before adding operational complexity. This is an adoption proposal. [P01, P04, E07] | Available persistence and deployment features are **vendor capability claims**, not independent estimates of maintenance effort. [P01, P03] |

The strongest directness to the brief comes from maintained project-state tasks and longitudinal human/enterprise studies, but each leaves gaps: continuous coding chains, short classroom interactions and observational enterprise activity do not jointly identify an intermittent owner's net gain. This is an assessment of this corpus, not a claim that no other relevant study exists. [M11, C07, E11]

Evidence outside software is useful but also bounded. The 2026-06-12 product-innovation field experiment supports separating idea generation from evaluative selection; it studies short professional collaborations with AI assistance, not autonomous project management. [P06]

## Dated disagreements that must remain visible

These comparisons are not estimates of one common effect. The dates identify the read report or version; the detailed RQ files preserve conditions and denominators. [M03, M09, C02, C10, E01, E02, E05, E06, E09, E10]

| Tension | Versions retained | Consequence for this review |
| --- | --- | --- |
| Memory validity versus operational reuse | Zep's **vendor architecture account**, 2025-01-20, versus the configuration-specific revocation study, 2026-09-08. | Representation and enforcement require separate tests; preserve the latter paper's internal abstract/body scope mismatch. RQ1 F1.2. [M03, M09] |
| Benefits versus costs of more agents | Anthropic's **vendor report**, 2025-06-13, versus the **vendor-authored** task-dependent scaling study, 2025-12-17. | Different task structures and comparison baselines prevent a general staffing rule. RQ2 F2.1. [C10, C02] |
| Measured slowdown versus later possible speedup | METR randomized report, 2025-07-12, versus its methodologically qualified update, 2026-02-24. | Retain both; the later estimates do not cleanly overturn the earlier result. RQ3 F3.1. [E01, E02] |
| Immediate handoff quality versus later maintenance proxies | *Echoes of AI*, 2026-06-09, versus the final MSR paper associated with the conference beginning 2026-04-13. | A null handoff finding and complexity increases concern different outcomes; neither determines future repair hours. RQ3 F3.2. [E05, E06] |
| Benchmark recommendation reversal | OpenAI **vendor audits**, 2026-02-23 and 2026-07-08. | Keep the initial Pro recommendation and its explicit withdrawal. Evaluator choice must remain revisable. RQ3 F3.4. [E09, E10] |
| Broad recovery language versus precise execution semantics | LangChain **vendor account**, 2026-04-20, and documentation accessed 2026-11-13. | Semantic continuation does not mean resuming at the same code line or obtaining exactly-once external effects. RQ4 F4.2. [P03, P04, P05] |

## A proposed operating pattern to investigate

The following combines findings into a candidate practice. Its full effectiveness remains untested; each step identifies the evidence that motivates it. One person may hold several roles, and separate responsibilities need not mean separate agents. [C04, C05]

1. **Establish the current contract.** Keep the goal, acceptance criteria, constraints, responsible people, permitted actions and unresolved decisions in a compact view linked to versioned evidence. Treat that view as revisable, with historical decisions still recoverable. [M04, M10]
2. **Assign bounded outputs.** For each work item, specify inputs, the artifact owner, dependencies, a completion check and an escalation destination. Use additional workers only with a reason to expect useful independent progress and a named integrator. [C03, C05]
3. **Separate new information from accepted change.** Record its source, scope and effective time; distinguish an authorized correction from contrary evidence or a newer quotation of old information. An unresolved conflict should stay visible until the appropriate evidence or person resolves it. [M03, M06, M08]
4. **Accept against evidence.** Inspect the actual artifact and its checks, not merely an agent's statement that the task is finished. Record the applicable version, limitations and deferred issues. Generation and selection should have distinct criteria. [C01, E12, P06]
5. **Leave a resumable handoff.** Record what changed, what already happened, what remains uncertain and the next permitted step. On return, reconcile current artifacts and external-action status with the saved record before continuing. [M12, P05]
6. **Review the cost of the process itself.** Count briefing, review, correction, reconciliation and maintenance as owner work. Keep waiting time and spending visible separately; retain failed and abandoned attempts. This accounting proposal follows from the divergence between activity, review load and measured task effort. [E01, E04, E11]

This pattern aims to make a person responsible for goals and tradeoffs while delegating bounded execution. It is not a finding that human approval at every step is optimal: the simulated collaboration evidence cannot establish real review effort, and interaction guidance supports considering interruption and correction costs. [C08, C09]

## Confidence, transfer and unresolved work

**Confidence assessment by this review:** confidence is stronger in the need to distinguish measurements and execution semantics than in any universal workflow recipe. The corpus includes randomized studies, observational panels, benchmarks, conceptual proposals and vendor reports; their results cannot be pooled as interchangeable project-level effect sizes. [E01, E03, E11, C05, P03]

The crucial unresolved question is whether the proposed records and controls reduce enough reconstruction and repair to repay their upkeep. StateHarness reports both benefits and regressions; enterprise activity gains coexist with review burdens; classroom collaboration measures do not establish delivery value. These observations motivate a later evaluation that follows accepted work across interruptions and subsequent corrections. [M11, E11, C07]

For a later study, compare an explicit baseline with incremental changes: project records first, then a specific coordination or recovery mechanism. Hold task evidence and resource limits constant when possible, log tool/model changes, and separate assisted drafting from autonomous action. A single-owner study would be useful local evidence, with limited generalizability; this proposed design is motivated by the confounds and scope boundaries in the reviewed work. [E02, E06, E12, P06]

## Testable hypotheses

The following are **proposed hypotheses, not findings or promises**. Numeric thresholds are provisional choices for a later protocol. Before testing, fix the task set, model/tools, cost boundary, acceptance rubric, serious-error definition and observation horizon; report uncertainty and failed attempts. Use a default quality guardrail of no more than a five-percentage-point decrease in blinded acceptance rate, plus no observed increase in serious errors; a small sample may remain inconclusive. The proposed protocol responds to the evaluation limitations above. [E07, E12]

H1: After matched interruptions of 24–72 hours, a source-linked current brief plus recoverable history will reduce median owner resumption time by at least 20% versus transcript-only handoff, while meeting the quality guardrail; measure time to the first correct productive action. Basis: F1.1, F1.5 and F3.5. [M01, M04, M11, E01]
H2: On replayed event sequences containing both authorized corrections and misleading newer restatements, explicit source, authority and effective-time records will halve stale-item actions versus latest-arrival overwrite, while increasing rejection of legitimate updates by no more than five percentage points. Basis: F1.2–F1.4. [M03, M05, M06, M07]
H3: At a fixed cost ceiling, selectively parallel workers with isolated outputs and an integrator will reduce median accepted-delivery time by at least 10% on low-dependency work versus one agent, meet the quality guardrail, and show a smaller or negative benefit on tightly sequential work. Basis: F2.1–F2.2. [C02, C03]
H4: For reversible work under delayed owner availability, a packaged decision queue with pauses only at required-authority boundaries will reduce owner interruption minutes by at least 20% versus asking after every step, without increasing unauthorized actions or missed acceptance criteria. Basis: F2.3–F2.4 and F1.7. [C04, C05, C09, M08]
H5: On matched artifact reviews, requirement-linked checks plus an explicit acceptance rubric will reduce the rate of flawed outputs accepted by at least 25% versus agent self-certification, while increasing total owner review minutes by no more than 10%; include defects discovered during a later change. Basis: F2.3 and F3.2–F3.4. [C01, E05, E09, E12]
H6: Across at least 30 injected interruption cases spanning before-action, after-action and lost-acknowledgement boundaries, durable action identifiers plus reconciliation will produce fewer duplicate external effects and lower median recovery effort than checkpointed conversation alone, with zero duplicate effects in the treatment sample. Basis: F4.2; this sample result would not establish a universal guarantee. [P04, P05]
H7: After a model or runtime substitution, an exported evidence/decision/artifact record will preserve at least 95% of predeclared current-state and permission answers and require less owner reconstruction time than transferring a conversation summary alone. Basis: F1.4, F1.6 and F4.6. [M07, M10, M12, P01]
H8: Over six weeks of intermittent owner work, the bounded operating pattern above will yield positive cumulative owner-hours saved after setup, review, repair and maintenance, with maintenance below 10% of the owner's declared project-time budget and the quality guardrail met, compared with the owner's baseline agent workflow. Basis: F3.1, F3.5 and F4.4; all three conditions must hold. [E01, E04, E07, E11]
