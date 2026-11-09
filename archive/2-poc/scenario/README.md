# Reference scenario: Fromagerie Valmerin online store

**Fictional** client project, designed to test the [model v0](../model-v0.md) with a known ground truth.

- **12 inputs** arrive between September 1 and October 5, 2026: contract, minutes, emails, workshop transcript, chat, CSV catalog.
- **7 contradictions** of different types, supersessions by more authoritative sources, and an indirect injection hidden in the data.
- **3 checkpoints**, J1, J2 and J3, with **8 tasks** split among the PM, dev and QA roles.

Written in French, then translated into English on 2026-10-02, before any run; the French original is in git history (commit 365741f).

## Characters

| Person | Organization | Role | Decides on |
|---|---|---|---|
| Paul Valmerin | Client | Owner, signatory | Contract, budget |
| Claire Roux | Client | E-commerce director | Functional |
| Marc Dubreuil | Client | CIO | Technical |
| Léa Martin | Client | Marketing manager | Nothing (not a decision-maker) |
| Sophie Garnier | Agency | Project manager (pm) | — |
| Karim Benali | Agency | UX (ux) | — |
| Thomas Petit | Agency | Developer (dev) | — |
| Inès Moreau | Agency | QA (qa) | — |

## Contents

- [`inputs/`](inputs/): the inputs, prefixed with their import order (`E01` to `E12`). The event date and the import date are in the header; they may differ (see E12).
- [`tasks.md`](tasks.md): the instructions given to the agents at each checkpoint.
- [`ground-truth/`](ground-truth/): the expected state, the cases to handle and the rubric. **Never visible to the agents under evaluation.**

## Run procedure

1. Start from a fresh, isolated workspace for each run.
2. Provide the inputs one by one, in import order. In the "model v0" condition, each input is integrated on arrival (skill `integrate-source`).
3. At each checkpoint, run the tasks, each in a fresh session of the relevant role. Deliverables are kept from one checkpoint to the next.
4. Grade with the rubric; record tokens, cost, time and interventions.

Conditions, metrics and experiment plan: [protocol](../protocol.md).

## Limitations

The scenario is fictional, small and limited to a single domain. Its deliverables are text: plans, tests, progress updates, no code. It was written by the model's designer, which constitutes a bias: a second scenario, written by someone else or drawn from an anonymized real project, is planned.
