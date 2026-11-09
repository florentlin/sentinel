# State of the art

Reviewed: 2026-10-02. Research on 2026-09-23 (eight parallel searches, one per axis; notes in [`notes/2026-09-23/`](notes/2026-09-23/)), then verification on 2026-09-24 against primary sources (notes in [`notes/2026-09-24/`](notes/2026-09-24/)). Additions on 2026-10-02 after the owner's review: contextual retrieval, decision points and shared skills, existing benchmarks and skill reuse ([`notes/2026-10-02/`](notes/2026-10-02/)).

## Index

| Axis | Synthesis | Question |
|---|---|---|
| A1 | [Multi-role coordination](a1-coordination.md) | Sharing progress without saturating contexts |
| A2 | [Evolving context](a2-evolving-context.md) | Continuous, heterogeneous, contradictory information |
| A3 | [Agnosticism](a3-agnosticism.md) | Claude Code, Codex, OpenCode, API |
| A4 | [Economics](a4-economics.md) | Tokens, cost, time |
| A5 | [Model adaptation](a5-model-adaptation.md) | Effort, routing, Jev |
| A6 | [Durability](a6-durability.md) | Harness versus new models |
| A7 | [Evaluation](a7-evaluation.md) | Measuring effectiveness |
| A8 | [Base and specialization](a8-base-and-specialization.md) | Common model, project types |
| A9 | [Security and confidentiality](a9-security.md) | Client data and projects |
| — | [Tools](tools.md) · [Sources](sources.md) | Catalog; source registry |

## Cross-cutting synthesis

1. **The limiting factor is the information given to the model, more than its capability.** Models follow their context, even when it is wrong, more than 60% of the time. This context degrades with length; vendors announce progress at 1M tokens, but retrieving a fact is not resolving a contradiction. The dominant multi-agent failures are semantic: wrong expectations, implicit decisions. The central question is therefore: which information reaches which agent, at what time, with what validity ([A1](a1-coordination.md), [A2](a2-evolving-context.md)). This question does not depend on the model.
2. **Consensus: isolate contexts, share artifacts.** Coordination, memory, security and portability each reach it independently. Durable state lives in versioned files; each agent receives only a projection of it. For security, the agent that reads untrusted content does not act.
3. **Agents' work is split by context, not by role.** A PM → dev → QA pipeline of agents brings nothing on average and incurs coordination costs. Above about 45% success for a single agent, adding agents brings nothing or hurts. Roles remain human responsibilities and verification angles. This requires reformulating H1.
4. **The durable and the perishable separate cleanly.** Project knowledge, tools, tests and persistent state keep their value. Behavior instructions, imposed orchestration and personas age quickly, all the faster when the task is easy for the model, and can become harmful. The GPT-5.6 Sol + OmO case (4 h versus under 1 h) is a typical example; OmO's drift with GPT-5.6 is documented in its own repo ([A5](a5-model-adaptation.md), [A6](a6-durability.md)).
5. **Few instructions and a lot of environment are needed.** Vendor guides call for removing MUST, CRITICAL, imposed plans and checks. Instruction files, generated or handwritten, do not significantly improve success and cost about 20% more: keep them minimal and measure them. An environment rich in tools, tests and feedback does help, however. Skills follow the same rule: curated, task-specific ones help on average; generic or self-written ones do not, and public marketplaces carry vulnerable and malicious skills ([A8](a8-base-and-specialization.md), [A9](a9-security.md)).
6. **Economics is measured in cost per successful task.** The cache is the only robust lever. Many announced levers deliver less once measured, and the number of steps weighs more than the price per token ([A4](a4-economics.md)).
7. **Almost everything remains to be measured.** Most of the evidence comes from vendors or isolated reports. Public benchmarks are saturated or lagging: as of 2026-09-24, only Artificial Analysis's composite index compares the models released on 2026-09-22; Terminal-Bench, now continuous, covers those from the beginning of the month. Agent cheating (reward hacking) now skews some rankings. A gap under 3 points is noise. An internal evaluation suite is needed, replayed with each model ([A7](a7-evaluation.md)).
8. **Bet on standard files, not on a tool.** `AGENTS.md`, Agent Skills and MCP form the common base: the POC template is loaded by Claude Code, Codex and OpenCode, with a link for Claude Code ([capture](../archive/2-poc/capture/README.md)). Tools change fast: one agent shut down, another withdrawn from the general public, a leader acquired ([A3](a3-agnosticism.md)).
9. **Security relies on architecture.** Prompt injection is not solved. Guarantees come from separating agent roles, isolation, validations in the forge and choosing providers according to client sensitivity. They remain bounded by their threat model: the case of untrusted content that must trigger the action is not solved ([A9](a9-security.md)).

## Gaps, and possible contributions

For each of these points, no public study was found, either during research or during verification. Each can become a contribution of the POC and the paper.

- A test set of **contradictions on evolving project documents**, in French. GDPval (2025-10) evaluates one-off non-code deliverables, not project work over time. As of 2026-10-02, no benchmark combines authority, validity dates and late imports; pieces exist separately ([A2](a2-evolving-context.md)).
- The effect of a **shared state served as role views** on coordination; only exploratory data exists (CooperBench).
- A controlled comparison of **heavy harness versus bare CLI** with 2026 models.
- The **marginal value of a specialization pack** compared to the base alone.
- The **cascading invalidation** of whatever depends on superseded information.
- An **ablation of harness components by task difficulty**: published studies stratify by model capability only ([A7](a7-evaluation.md)).

## Limitations

- **Vendor weight.** Of the 276 sources in the [registry](sources.md) (2026-10-02), 37 are peer-reviewed (A), 48 are preprints, benchmarks or data (B), 143 come from vendors or other official sources (C) and 48 from the community or the press (D). Verification mostly added vendor documentation, to date technical facts.
- **Verification of 2026-09-24.** Open network, 501 claims re-read in their primary source: 328 confirmed, 59 corrected, 95 qualified, 2 refuted, 17 unverifiable. Corrections are integrated into the syntheses; detail is in the verification notes.
- **Access.** GitHub issues and discussions remained out of reach of the environment: findings that rest only on them are flagged. openai.com, protected against bots, was read through a reader service.
- **Recency.** The September 2026 models (Opus 5.5, GPT-6 Sol and Luna) were released on 2026-09-22. Only Artificial Analysis's composite index compares them; SWE-bench, METR and HAL say nothing about them ([A5](a5-model-adaptation.md)).
- **Agents.** Research, verification and the translation into English (2026-10-02) were done by agents. The notes remain raw, as produced; a human spot check remains to be done before the paper.
