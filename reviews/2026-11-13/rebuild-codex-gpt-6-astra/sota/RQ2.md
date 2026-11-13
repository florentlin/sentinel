# RQ2 — Coordination, delegation and human control (core)

Research question: Which divisions of work, roles, handoffs, controls and human–agent interaction patterns make multi-session projects efficient, and when are multiple agents justified?

Cutoff and access date: **2026-11-13**. The synthesis distinguishes empirical findings, authors' proposals and this dossier's proposed operating choices. Source dates below identify the particular publication or manuscript version read; later dates do not automatically imply stronger evidence.

## Findings and evidence comparison

### F2.1 — Multiple agents are a conditional intervention, not a default efficiency gain

**Supported finding.** Published results point in different directions under different task structures and budgets. They do not establish a universally optimal agent count. [C02, C03, C10]

| Dated evidence | Result and conditions | Interpretation and boundary |
|---|---|---|
| 2025-06-13, Anthropic engineering account | **Vendor claim:** its research team configuration beat single-agent Opus 4 by 90.2% on an internal evaluation; multi-agent runs used about 15 times the tokens of chat interactions. | Breadth-oriented research with independent searches; the token denominator is chat, not the single-agent comparison. [C10] |
| 2025-12-17, scaling study v2 | **Vendor-authored preprint:** across 180 configurations, centralized coordination improved Finance Agent performance by 80.8% relative to its single-agent baseline, while every tested multi-agent variant degraded sequential PlanCraft performance by 39–70%. | Authors report matched tools and budgets, but reconciliation with differing appendix iteration ceilings is unclear. These are benchmark-specific relative changes, not owner-productivity percentages. [C02] |
| 2026-03-23, CAID | Controlled software benchmarks favored structured delegation, but higher API costs and no substantial runtime reduction remained. | Accuracy, elapsed time and cost can move differently. An improvement in one is not evidence of improvement in all three. [C03] |

**Inference for the owner.** Start with a single accountable execution path. Consider additional agents only when the work has separable evidence gathering, independently verifiable outputs, or isolated artifact changes. Record the expected gain before adding a worker and compare it with a single-agent baseline at comparable quality and resource limits. This rule is a synthesis to test, not a validated threshold. [C02, C03, C10]

### F2.2 — Parallel artifact work needs isolation and an explicit integration owner

**Supported finding.** CAID combines dependency-aware assignments, separate worktrees, commits and manager-controlled integration. In one PaperBench ablation, soft separation by instructions scored 55.5 against 57.2 for a single agent and 63.3 with worktree isolation. More workers did not improve performance monotonically. These findings concern the evaluated software tasks, not all project work. [C03]

**Design proposal.** Define tasks by outputs and dependencies, not merely professional titles. Assign one owner to each mutable artifact; group tightly coupled work together. A parallel worker should return a versioned artifact and verification evidence, after which an integrator checks the combined result. For documents, the analogous design is separate sections or proposed patches with a named editor. That extension beyond code remains an inference. [C03]

### F2.3 — Responsibility must survive the handoff

**Supported finding.** MAST identifies 14 failure modes across 1,642 traces, including ignored information, clarification failures, incomplete verification and premature termination. Adding a verifier does not ensure that verification checks the actual task requirements. Its taxonomy is a diagnostic instrument, not a universal causal estimate of failure prevalence. [C01]

**Vendor-authored proposal.** Intelligent AI Delegation treats delegation as transferring bounded authority and responsibility, with verification designed before assignment. It also proposes permissions that narrow through subdelegation. This is a conceptual framework; it does not experimentally establish a productivity gain from its complete design. [C05]

**Additional, qualified evidence.** A 2026-06-16 study reports higher mean performance for shared responsibility memory plus approval gates than for unstructured teams. All collaborators, including the nominal humans, were simulated by the same model. Its 1,482 sessions therefore support a coordination hypothesis, not a finding that real human approvals save time. [C08]

**Design proposal.** Treat a handoff as accepted only when the recipient can identify: goal, scope, current version, dependencies, relevant evidence, unresolved assumptions, permitted actions, completion test and escalation destination. Completion should mean the output passed the agreed acceptance check, rather than that a worker stopped speaking. Retain rejected outputs with their reasons so that a later session does not silently revive them. [C01, C05, C08]

### F2.4 — Human control should be easy to exercise and sensitive to the decision

**Supported finding.** Dong and colleagues analyzed 91 project rule files and interviewed 15 expert engineers. The vendor-authored preprint describes expectations for concise updates, clarification under uncertainty, collaboration on plans and learning from feedback; expectations vary with work context. These are observed preferences and aspirations, not experimentally verified gains. [C04]

**Established design guidance, vendor-authored study.** Amershi and colleagues evaluated interaction guidelines with 49 practitioners across 20 AI products. The guidance includes timing interruptions, enabling correction and dismissal, and narrowing service when uncertain. The study predates present LLM agents, so its transfer is a design rationale rather than direct evidence about autonomous project execution. [C09]

**Design proposal for a part-time owner.** Use three response classes: proceed within an agreed reversible scope; report a consequential assumption without blocking independent work; pause a dependent action when required authority or an acceptance criterion is missing. Escalations should package the decision, evidence, alternatives and expected delay. The owner can then spend attention on consequential choices instead of reconstructing every execution trace. The precise boundaries require local evaluation. [C04, C05, C09]

### F2.5 — A resumable workflow needs both task state and execution state

**Supported mechanism, limited outcome claim.** Magentic-One maintains task and progress ledgers, detects stalls and replans. Its **vendor-reported** ablation removed several orchestration capabilities together and reduced GAIA performance by 31%; this does not isolate the causal benefit of any single ledger. Its ledgers are task-local, so multi-session persistence is an extrapolation. [C11]

**Vendor implementation account.** Anthropic describes resumable execution, regular checkpoints and tracing as production reliability mechanisms. This is an implementation report without a controlled estimate of owner time saved. [C10]

**Design proposal.** End each working period with two linked records: a decision state, explaining what is accepted, disputed or awaiting input; and an execution state, identifying completed actions, artifact versions, pending work and the next safe step. On resumption, verify whether the environment and task assumptions still match those records. A checkpoint should identify what already happened externally so that recovery does not repeat a consequential action merely because its conversational acknowledgment was lost. [C10, C11]

### F2.6 — Separate authority from untrusted content; measure security's utility cost

**Academic/vendor research guidance.** The 2025-06-27 security-pattern paper proposes architectures that keep untrusted material away from privileged action selection, including restricted subagents and constrained return values. It warns that confirmation alone can miss malicious behavior embedded in generated code. Its guarantees depend on the particular threat model and enforced boundaries. [C06]

**Newer, bounded evidence.** A 2026-06-25 **vendor-affiliated independent reproduction** of Progent reduced mean attack success from 25.8% to 4.2%, while task utility fell from 45.2% to 27.1%. It used one small model, three runs and a limited adaptive attack. This supports testing tradeoffs; it does not certify general resistance. [C12]

These are not contradictory security verdicts: the earlier architectural argument concerns enforced assumptions, whereas the later experiment measures one implementation and attack setting. Neither supports treating arbitrary agent-to-agent text as safe simply because it came from another agent. **Design proposal:** explicitly scope read, write and external-action permissions, and evaluate the complete delegation chain, including the information returned to a privileged coordinator. [C05, C06, C12]

### F2.7 — A pleasant or busy team is not sufficient evidence of project effectiveness

**Longitudinal evidence.** In the 2026-10-29 *Out of sync* preprint, 17 undergraduate teams worked with an agent across weekly sessions. Supportive-agent teams improved relative to cognitive-agent teams on perceived collaboration while still rating their agent less helpful. Four sessions entered the primary analysis; configuration changes and excluded sessions limit interpretation. The study measures perceived processes, not professional delivery productivity or a part-time owner's time savings. [C07]

**Inference.** Track output acceptance, human effort and the ability to resume separately from helpfulness ratings, message volume or willingness to call the agent a teammate. Repeat observations across sessions and record changes to prompts, tools and models. The field study motivates this measurement distinction; it cannot tell us the necessary duration for a professional project trial. [C07, C08]

## F2.8 — Proposed minimum operating arrangement for one part-time owner

The following is a **design proposal** derived from the findings above, not an experimentally validated organization chart. One person may hold several human responsibilities; an agent role need not require another concurrent agent. [C03, C04, C05]

| Responsibility | Proposed allocation | Concrete handoff or control |
|---|---|---|
| Choose goals and accept tradeoffs | Human owner | A short outcome definition, priorities and acceptance criteria; revise these explicitly when new information changes the decision. [C04, C05] |
| Plan and integrate | One coordinator, initially the main agent | Dependency list, bounded assignments and a queue of decisions that only the owner can resolve. [C03, C11] |
| Produce artifacts | One executor by default; temporary additional workers for justified parallel work | Named output, permitted workspace, budget and evidence of completion. [C02, C03] |
| Verify acceptance | Tools where checks are executable; a reviewer where judgment is needed; owner for final consequential choices | Check against requirements and inspect combined artifacts, not only each worker's summary. [C01, C04] |
| Maintain continuity | Coordinator with owner review of consequential changes | Versioned status and decision records, plus explicit unresolved disagreements. [C10, C11] |

For a future evaluation, propose a fixed queue of comparable project increments and compare three arrangements: owner plus one agent; that arrangement with explicit handoff and checkpoint records; and the recorded arrangement with selective parallel workers. Keep quality criteria and task difficulty visible. This separates the value of coordination records from the value of additional agents. It is an experimental design choice motivated by the confounds and task dependence in the reviewed evidence. [C02, C03, C08]

Proposed measures are:

- **Accepted progress per owner hour:** accepted increments divided by active owner time, including specification, reviewing, correction and reconciliation. Record raw counts and times to avoid hiding changes in task size. [C04, C05]
- **Calendar completion time:** elapsed time to accepted output, with waiting for the owner recorded separately from agent execution and integration. [C03]
- **Rework and recovery:** rejected handoffs, integration defects, repeated mistakes, and time from resumption to the next accepted step. [C01, C11]
- **Resource cost:** model/tool expenditure per accepted increment; include unsuccessful branches and verification. [C02, C12]
- **Control burden and failures:** interruptions, decision latency, denied operations and unauthorized side effects; compare security constraints with retained task utility. [C06, C09, C12]

## What remains unknown

The direct evidence for a single part-time owner managing one evolving project across many interruptions is thin in this corpus. The controlled studies predominantly evaluate bounded benchmark tasks; the human evidence covers preferences or a small classroom deployment. No reviewed study establishes the best default staffing ratio, checkpoint frequency or escalation policy for the situation in the brief. [C02, C03, C04, C07, C09]

The next research step should therefore test the proposed arrangement under actual intermittent availability, contradictory requirements and delayed review. Measure whether reduced owner effort persists after counting setup, maintenance and correction, and whether improvements survive model or tool changes. These are open tests derived from the evidence boundaries, not claims that the proposed process already works. [C03, C04, C07, C11]
