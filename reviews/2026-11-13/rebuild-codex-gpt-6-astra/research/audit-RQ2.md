# Bounded independent audit of RQ2

Date: 2026-11-13. Read-only review of RQ2 plus direct primary-text checks for C02 and C03; no discovery searches. Other source claims were not independently revalidated.

- **C02 budget wording needs qualification.** Section 4.1 reports matched total iterations and section 4.4 reports matched reasoning-token budgets, but Appendix E.2 specifies different architecture-specific iteration ceilings. Replace the unqualified “study controls ... computational budgets” with “authors report matched reasoning budgets; appendix iteration ceilings differ, leaving budget reconciliation unclear.” This flags reporting ambiguity, not proof that token matching failed. Primary anchors: [C02, sections 4.1/4.4 and Appendix E.2](https://arxiv.org/html/2512.08296v2).
- **C02 relative changes are correctly characterized.** Section 4.2 supports the cited benchmark-specific direction and relative-change interpretation. No numerical correction requested. [C02](https://arxiv.org/html/2512.08296v2)
- **C03 bounded audit clean.** Sections 2.1–2.3 support delegation/isolation/integration; Table 3 supports the isolation comparison; section 4.2 supports nonmonotonic parallelism; section 6 supports the cost/runtime limitation. Its comparison holds the agent substrate fixed, not total resource use, so avoid adding an equal-cost interpretation. [C03](https://arxiv.org/html/2603.21489v1)
- Citation coverage is present for the inspected empirical claims. Proposed operating rules and measures are explicitly labeled as proposals or inference; no correction needed on that distinction.

RQ2 was not edited. The single recommended change is the C02 budget caveat above.
