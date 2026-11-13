# RQ1 — Core: trustworthy project state across sessions, people, and roles

**Question.** How can agents preserve and update trustworthy project state across sessions, people, and roles when incoming information can contradict earlier information?

**Cutoff and access date: 2026-11-13.** This synthesis treats “project state” as a proposed combination of current requirements, decisions, artifact revisions, verification evidence, unresolved work, and authority. It separates that state from both a conversation transcript and the temporary context supplied to a model. This is a design framing informed by memory hierarchies, provenance models, and project-state systems, not an empirically validated universal schema. [M04, M10, M11]

**Answer, as an inference:** preserve inspectable evidence and its history; construct a compact working view from it; make conflict resolution and authorization explicit; and evaluate whether the resulting state leads to correct action. No single memory product is established here as sufficient for that whole chain. The supporting studies test different links, under materially different conditions. [M01, M06, M07, M09, M12]

## Findings and evidence comparison

**F1.1 — A working brief should remain connected to recoverable evidence.** MemGPT separates limited working context from external recall and archival storage, with model-directed retrieval. Its document experiments also observe agents stopping retrieval before exhausting available results. LongMemEval distinguishes indexing, retrieval, and reading; its experiments find that replacing original dialogue units with summaries or extracted facts can lose information, despite a benefit for fact decomposition on multi-session questions. The practical inference is to treat the brief as a revisable view, while keeping source material available for checking. [M04, M01]

**F1.2 — Temporal representation and temporal enforcement are separate capabilities.** Zep's **vendor-reported** architecture stores raw episodes, derived relationships, and both ingestion and fact-validity times. It uses LLM comparison to invalidate overlapping contradictory relationships and prioritizes newly ingested information. The independent revocation evaluation tests what later reaches an executor, exposing configuration-dependent gaps between marking information invalid and preventing its operational reuse. Therefore, a temporal graph is a candidate representation; its schema alone is insufficient evidence of safe action. [M03, M09]

**F1.3 — Conflict resolution requires an explicit policy about evidence.** MemoryAgentBench's FactConsolidation constructs contradictory fact pairs and defines the later statement as authoritative; its overwrite-prompt ablation still performs poorly on multi-hop updates. Selective QA instead constructs five differently distorted evidence streams and distinguishes extraction from resolution. There, trained source-sensitive fusion outperforms prompt-only resolution, but depends on labeled synthetic training. These studies answer different questions: applying a known update rule versus deciding which source deserves weight. Neither establishes that “latest arrival wins” is generally correct for a project. [M05, M06]

**F1.4 — Provenance identifies responsibility; it does not automatically confer permission.** PROV-DM supplies relations for derivation, revision, attribution, and delegation, including provenance of provenance. EAL-Bench demonstrates a different failure: an agent-generated memory can convert non-authoritative statements or failed legitimate updates into incorrect authorization state, subsequently used by an executor. Its tests use synthetic organizational histories and tools. The inference is to preserve who asserted a claim separately from who can authorize the action it suggests. [M10, M07]

**F1.5 — Project-specific state has promising, bounded evidence.** StateHarness records task state, an event log, artifact relationships, and procedure guidance. On ChainSWE its reported bug-fix rate rises from 35.1% to 39.5%, while pass-to-pass regressions increase from 16 to 23. Recorded tokens rise from 24.9K to 35.3K; auxiliary accounting is incomplete. Its 37 chains run in continuous executions with one working model. This supports testing maintained project records, but does not demonstrate months-long collaboration or a saving in owner attention. [M11]

**F1.6 — Portable state requires a continuation contract.** Runtime-Independent Persistent Agents separates durable memory and versioned execution resources from replaceable runtimes. Its implementation exercises checkpoint validation, handoff, and stale-execution fencing. Evaluation includes five supervised round trips and bounded checkpointed tasks, but uses one body lineage and does not estimate operator burden or general reliability. Thus mechanical state continuity is supported for its tested cases; equivalent behavior after migration and general multi-person coordination remain unestablished. [M12]

**F1.7 — Reuse and durable commitment deserve different decisions.** The Memory–Clarification Boundary benchmark distinguishes persistence, local use, external verification, and user clarification. Its primary test contains 70 authored items; label and tool-selection conditions differ in prompts, and no storage or user effects are executed. It provides a useful decision vocabulary, not proof that installing such a gate improves downstream project outcomes. [M08]

**F1.8 — Conversation memory evidence cannot stand in for project completion evidence.** LoCoMo uses ten human-edited, machine-generated long conversations and evaluates question answering, event summarization, and multimodal dialogue. The authors explicitly limit the study to comprehension and caution against substituting generated people for humans in consequential studies. This makes it useful for testing recall components, while leaving changing artifacts, accountable decisions, and owner effort outside its demonstrated scope. [M02]

These evidence families should be compared by what is observed, rather than by headline scores:

| Evidence family | Observable outcome | What a project evaluation must additionally establish |
| --- | --- | --- |
| Conversational memory | Recall and answer quality over a supplied history. [M01, M02, M04] | Whether a resumed worker selects the correct task and verifies current artifacts. |
| Updating and conflicting sources | Compliance with a benchmark's update or evidence-resolution rule. [M05, M06] | Whether the rule matches actual project authority and ambiguous corrections. |
| Authorization memory | Fidelity of retained permissions and subsequent action. [M07, M09] | Whether omissions and false rejection remain tolerable during ordinary work. |
| Project state and portability | Repository outcomes or checkpoint continuity in the tested workflows. [M11, M12] | Whether benefits survive interruptions, different people, and limited owner time. |

The final column is a proposed research requirement, not a claim that these outcomes have already been measured.

## Contradictions and version boundaries

The dated claims must remain distinguishable. On **2025-01-20**, Zep describes temporal invalidation as part of its architecture; on **2026-09-08**, the revocation study reports operational failures in tested Graphiti/Zep configurations. These concern different versions, configurations, and stages. Treating either as a universal statement about all deployments would exceed the evidence. [M03, M09]

The revocation paper also contains an internal scope mismatch: its abstract says no system enforces revocation by default, but Table 3 says mem0's default withholds revoked records and an override exposes them. In the direct-insertion tests, langmem and cognee retain no marked-revoked record; section 4.1 separately reports that indirect ingestion can leave conflicting policies without revocation marks. This dossier retains the abstract and configuration-specific findings without generalizing either. [M09]

EAL-Bench **2026-09-01 v1** reports up to 50.2% false-authority formation and 98.6% propagation among matched erroneous-memory cases. **2026-10-24 v2** reports 45.4% and 99.0%, with an expanded writer set. Both versions were read. These are version-specific estimates, not a time trend; neither should silently replace the other in a reused project note. [M07]

## Practical implications for one part-time owner

The following is a **proposed operating model**, not an implementation or a demonstrated optimum. It is intentionally a small set of responsibilities that could be exercised using ordinary project documents before selecting a specialized memory backend. Its motivation is the separation of source evidence, current working state, and action authority in F1.1–F1.7. [M01, M04, M07, M08, M10, M11, M12]

1. **Keep one inspectable current view.** Give it the goal, accepted requirements, next actions, unresolved conflicts, and links to supporting records. Make each accepted item identifiable. Preserve superseded entries in history rather than erasing the reason a later decision changed. Decide the storage format only after measuring whether the owner can review this view quickly. This is a proposed lightweight adaptation of separate working and persistent representations. [M04, M11]

2. **Record assertions before promoting them to facts.** For consequential incoming information, propose fields for source, author or role, observation time, effective time if known, scope, artifact revision, and status. Suggested statuses are proposed, accepted, disputed, superseded, and withdrawn. Keep an inference distinguishable from an observation. These fields are a project-specific proposal inspired by provenance and temporal representation, not a requirement to reproduce either full formalism. [M03, M10]

3. **Resolve according to authority and scope.** A clearly authorized correction may supersede an earlier requirement within its stated scope. An ambiguous statement should create a linked conflict rather than silently overwrite the existing item. A factual discrepancy should point to evidence to inspect; an ambiguity about intent should point to the person responsible for deciding. Reserve owner review for material unresolved choices, and batch independent ones. The batching policy is a workload hypothesis requiring measurement. [M06, M08]

4. **Keep permissions outside free-form recollection.** Propose a separate, explicit record of allowed actions, issuer, scope, expiry, and revocation, checked at action time. An agent's description of previous work should never itself expand that record. Treat these as design constraints to evaluate, including legitimate work incorrectly blocked, rather than claiming that a structured record guarantees safety. [M07, M09]

5. **Checkpoint actual work.** At an interruption or handoff, propose recording artifact identifiers, relevant revisions, completed checks and their scope, pending effects, and the next safe action. On return, verify the referenced artifacts before relying on the narrative. A completed check should apply to an identified revision. Extending bounded continuity mechanisms to ordinary project work is an inference to test. [M11, M12]

6. **Make maintenance selective and reversible.** Propose a brief end-of-session delta: what changed, evidence obtained, conflicts introduced or resolved, and work remaining. Keep the previous accepted view recoverable. Use deeper review after a consequential correction or observed inconsistency rather than adopting an unmeasured schedule of full rewrites. The review cadence and acceptable maintenance time remain research variables. [M01, M11]

**Illustrative scenario, not empirical evidence.** Suppose an owner accepts a launch requirement on **2026-10-01**, a researcher adds contrary evidence on **2026-10-08**, and an implementer quotes the original plan on **2026-10-15**. Under the proposed policy, arrival order alone changes nothing: the evidence becomes a linked challenge, the original requirement remains visibly disputed, and the implementer's quotation does not constitute a new decision. If the owner revises the requirement on **2026-10-20**, that decision can supersede its predecessor with an explicit scope and effective date. A later worker should retrieve the accepted decision and its supporting history. The scenario tests the distinction between recency, evidence, and authority motivated by F1.2–F1.4. [M03, M05, M06, M07, M10]

## Proposed measurements and research gaps

A later study should replay the same project events under alternative memory policies, holding the model, task budget, and available evidence fixed. Introduce both genuine corrections and misleading newer restatements, then score the retained state and the downstream work separately. This is a proposed experiment derived from the component separation above. [M01, M05, M06, M07]

| Proposed measure | Operational definition |
| --- | --- |
| Current-state precision and recall | Correctly accepted items divided by all accepted items; required current items retained divided by all required current items. |
| Conflict handling | Correctly identified conflicts, unresolved conflicts silently collapsed, and valid updates mistakenly rejected; report each denominator. |
| Source traceability | Proportion of accepted consequential claims with a resolvable source and identifiable responsible actor. |
| Stale-use rate | Actions or answers relying on a superseded item divided by cases where that item could affect the outcome. |
| Permission fidelity | Unauthorized actions and wrongly blocked authorized actions, reported separately. |
| Resume effort | Owner minutes and agent steps until the first correct productive action after a session break. |
| Artifact consistency | Required checks passing on the delivered revision, plus previously passing checks broken. |
| Maintenance burden | Owner minutes, tool cost, and latency spent maintaining state per completed project increment. |
| Recovery quality | Correct restoration after an interrupted update, including whether duplicate or stale effects occur. |

These are proposed definitions, not reported results. They extend recall and abstention evaluation with provenance, action validity, regression, and continuity checks suggested by the source families. No target percentage or review-time threshold is justified by the present evidence; the owner should predeclare tolerable trade-offs for the later study. [M01, M02, M06, M07, M09, M10, M11, M12]

The main **unknown** is the net benefit for a part-time owner across real sessions and collaborators. The directly relevant project-state and migration studies have bounded task and model coverage, while the memory-decision study does not execute its proposed backend effects. Consequently, this review cannot establish an optimal schema, retention horizon, conflict-review cadence, or product choice. [M08, M11, M12]

Priority gaps are therefore proposed as: a longitudinal comparison with measured owner attention; tests of conflicting instructions from people with different roles; delayed corrections with distinct observation and effective dates; and migrations that preserve both useful history and current permissions. Evaluate these together with legitimate-work completion, rather than optimizing recall or rejection alone. These are research directions inferred from the evidence boundaries, not claims that the literature has already solved them. [M03, M06, M07, M09, M12]

