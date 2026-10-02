# 0005 — Scenario validity protocol

- Date: 2026-10-02
- Status: proposed, pending the owner's decision

## Context

The reference scenario was written by the model's author from the contradiction types found in the literature, not from agency projects. The owner asks how to know it is representative, and fears overfitting. No public benchmark combines authority, validity dates and late imports over project documents ([A2](../1-state-of-the-art/a2-evolving-context.md), finding 14). Benchmark reviews describe procedures that make a hand-written benchmark defensible ([A7](../1-state-of-the-art/a7-evaluation.md), finding 8).

## Decision

1. **Construct.** E2 measures detection, classification, application of authority and dates, propagation to deliverables and escalation. It does not measure parsing, formatting or language.
2. **Coverage.** Cases C1–C7, R, I1 and the late import (E12) are mapped to published conflict taxonomies; empty cells are listed.
3. **Grounding.** Each case gets at least one anonymized real occurrence from agency projects.
4. **Practitioner panel.** Three to five people outside the design rate the realism of each input and case; any item rated "realistic" by fewer than 80% of them is rewritten.
5. **Blind re-solve.** Two practitioners derive the J1–J3 states from the inputs alone; each disagreement with the ground truth is examined.
6. **Controls.** Agents that do nothing, apply "latest wins" or escalate everything must score low. Non-conflicting updates measure false alarms.
7. **Variants.** Histories that reach the same final state in another order, with the late import moved or a low-authority claim repeated; the French original (commit 365741f) as a language variant.
8. **External probes.** Two or three models are ranked on the scenario and on public probes (latest-wins facts, source preference, changing requirements); divergences are examined.
9. **Held out.** The second scenario, drawn by stratified sampling from a real project history and written by someone else, serves for evaluation only: model v0 is never tuned on it. A canary string marks both scenarios.

## Consequences

- Representativeness becomes a documented argument rather than an assumption; one scenario still cannot prove it.
- Steps 3 to 5 and the second scenario need agency material and practitioner time.
- Steps 6 to 8 add runs to the first batch.
