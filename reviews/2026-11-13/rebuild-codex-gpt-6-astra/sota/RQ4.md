# RQ4 — Adoption and maintenance for a part-time owner (secondary)

Research question: Which capabilities should a part-time owner adopt, reuse, or defer, given their maintenance burden and the strength of the evidence?

Cutoff and access date: 2026-11-13. This section makes conditional adoption proposals. It does not select a product, estimate an unspecified budget, or implement a system.

## F4.1 — Available infrastructure is evidence of capability, not of net benefit

**Official vendor documentation:** LangGraph distinguishes thread checkpoints from cross-thread stores. It also states that its in-memory checkpointer loses state on process restart. Persistence therefore needs an explicit storage choice; a demonstration that remembers a conversation is insufficient evidence of recovery after a restart. [P01]

**Vendor claim, 2026-04-20:** LangChain describes a combined runtime for persistence, human review, tracing, authorization and deployment. The article establishes a concrete implementation option, but supplies no controlled comparison of a part-time owner's operating effort. Reusing such capabilities is a candidate to evaluate, not a demonstrated low-maintenance outcome. [P03]

**Review inference:** begin with a bounded workflow and add infrastructure to address observed failure modes. The case for selective complexity follows from task-dependent coordination results and software experiments in which quality gains did not bring equivalent runtime savings. Those studies do not measure this owner's maintenance budget. [C02, C03]

## F4.2 — Resumption requires precise handling of actions already taken

**Dated tension, retained:** the 2026-04-20 vendor article describes continuation from the interruption point. The interrupt documentation accessed on 2026-11-13 specifies that the interrupted node starts again from its beginning. Treat the former as a high-level account and the latter as the operational contract, rather than assuming evidence of a product behavior change. [P03, P04]

**Official vendor semantics:** retrying a node gives at-least-once execution, not exactly-once external effects. The fault-tolerance guide requires durable operation identity and external deduplication; a lost acknowledgement leaves the outcome unknown until reconciled. These details matter when judging a proposed recovery mechanism. They do not establish a measured failure probability. [P05]

**Adoption proposal:** before enabling unattended writes, test interruption immediately before and after an external action and before its acknowledgement is stored. Require a recoverable pending-action record and a way to check what occurred. A draft-producing workflow can be assessed separately from the mechanism that publishes it. This is a proposed acceptance gate derived from documented execution boundaries. [P04, P05]

## F4.3 — Integration protocols do not supply project authority by themselves

The MCP security guidance for revision 2026-07-28 specifies per-client consent, token-audience checks, and scope controls; it warns against relying on claimed token scopes without server-side authorization. These are **official requirements and recommendations**, not evidence that an installed connector meets them. [P02]

**Adoption proposal:** distinguish permission to read evidence, permission to change a draft, and authority to commit an external action. Keep the current delegation scope inspectable and withdraw it when responsibilities change. Protocol compatibility should be checked separately from application authorization and task acceptance. This proposal joins protocol guidance to the vendor-authored conceptual delegation framework; neither validates a complete project-management system. [P02, C05]

## F4.4 — Reuse choices should be triggered by measured needs

The following is a **decision framework proposed by this review**, not a ranking validated in a comparative trial. Its capability descriptions come from official vendor documentation; its adoption triggers are hypotheses to test locally. [P01, P03, P04, P05]

| Candidate arrangement | Documented mechanism or research basis | Proposed trigger and burden to measure |
| --- | --- | --- |
| One agent with explicit work ownership and reviewed handoffs | Delegation and isolation studies motivate bounded assignments and integration checks. [C03, C05] | Initial comparator. Measure briefing, resumption, reconciliation and review effort before adding workers. [C03] |
| Persistent workflow runtime | Thread checkpoints, cross-thread storage and durable review pauses are documented capabilities. **Vendor sources.** [P01, P04] | Add when interrupted work or delayed decisions repeatedly require reconstruction. Count storage setup, retention, upgrades and recovery work. [P01, P04] |
| Managed runtime | Integrated tracing and deployment options are described in the vendor account. **Vendor claim.** [P03] | Compare subscription/usage charges plus administration against the work otherwise required; do not assume outsourcing removes all owner effort. [P03] |
| Selective additional agents | Controlled results depend on task structure and artifact integration. [C02, C03] | Add for a separable work item with a measurable queue or elapsed-time benefit. Count duplicated work and integration/review time. [C02, C03] |
| External tool connections | Official protocol guidance defines authorization boundaries and mitigations. [P02] | Add the smallest task-relevant permission scope; assess its operational and review burden before widening access. [P02] |
| Custom orchestration and recovery | Existing documentation exposes retry, interruption and action-reconciliation obligations. **Vendor sources.** [P04, P05] | Consider only after an existing arrangement fails a written requirement. Count ongoing obligations as well as initial construction. [P05] |

For planning, define a declared horizon and record setup hours, maintenance hours, per-item owner effort and eligible item volume. A proposed break-even condition is: cumulative owner hours saved on accepted work exceed setup plus maintenance hours over that horizon, while quality remains within a predeclared tolerance. Track cash, elapsed time and other people's effort separately. This is this review's decision rule, motivated by cost/time tradeoffs in the studies; it is not a break-even estimate supplied by them. [C02, C03]

## F4.5 — Evidence outside software still has a limited project horizon

The **2026-06-12 peer-reviewed** Cybernetic Teammate study analyzes 791 P&G professionals in a randomized individual/team and AI/no-AI design. AI-assisted individuals improved mean solution quality over individuals without AI; the process analysis separates stronger idea generation from selecting the best idea. This is adjacent evidence for knowledge-work collaboration, using one-day product-innovation workshops, not autonomous agents managing persistent projects. Industry-partner authorship and financial support are disclosed. Its short horizon and transient teams limit transfer to the brief's setting. [P06]

**Inference:** retain generation and acceptance as separate responsibilities when considering adoption outside code, and assess them across repeated sessions before extrapolating a one-day gain. [P06]

## F4.6 — What to defer and what remains unknown

**Proposed deferrals:** persistent agent teams without demonstrated separable work; a custom framework before a capability gap is observed; and unattended external actions before interruption/recovery behavior has been checked. These are conditional choices grounded in coordination costs and execution semantics, not universal prohibitions. [C02, C03, P05]

For a later assessment, require an export-and-resume scenario: another permitted tool or agent must reconstruct the current goal, decisions, unresolved conflicts and artifact versions from the retained records. Score missing or stale state and owner reconstruction time. Documentation of cross-thread storage alone does not demonstrate this application-level portability; the proposed test evaluates a distinct requirement. [P01]

The reviewed evidence does not establish a maintenance-hour estimate, optimum agent count or guaranteed return for one part-time owner. Evidence spans bounded coordination experiments, a classroom deployment, short professional workshops and documented runtime capabilities. A modest, measured adoption comparison is therefore the proposed next empirical step after this review. [C02, C03, C07, P03, P06]
