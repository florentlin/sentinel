# Review guide — 2026-10-02

Delete once the review is done; decisions go to `decisions/`.

## Recorded from the reviews of 2026-10-02

- **English everywhere**, AI rules included ([0004](decisions/0004-english-everywhere.md)).
- **Hypotheses** ([problem statement](0-framing/problem-statement.md), v1.3): H1, H2, H3, H5, H6 and H7 approved. H4 changed: after a failed check, the decision model chooses between a retry at higher effort and stopping to report to the user; each harness gets the decision points it supports, nothing more. H8 added (pre-task skill selection).
- **H1, file growth**: agents read bounded views, never whole files; rules and a size check in [model v0](2-poc/model-v0.md#reading-and-growth).
- **RQ7** asks how to measure the system built around a model, separately from the model. The [methodology](0-framing/methodology.md#measuring-a-system-around-a-model) now answers it in general: a lift profile against a bare reference, per model and per task difficulty.
- **Scenario**: kept for now; alternatives may come from models of other families or from adapted client problems ([0003](decisions/0003-fictional-scenario-and-preregistration.md)).
- **Platforms**: Claude Code and Codex on the owner's subscriptions; OpenCode with DeepSeek, the only paid part ([protocol](2-poc/protocol.md#to-decide-before-launching)).
- **Data protection**: decided by the project owner; no blocker while the data is fictional.

## Next: contents to check

1. [Source hierarchy and supersession rule](2-poc/model-v0.md#source-hierarchy): do they match how the agency settles conflicts?
2. [Scenario ground truth](2-poc/scenario/ground-truth/README.md): would an agency project manager handle the 7 contradictions the same way?
3. The 5 [skills of the template](2-poc/template/.agents/skills/): do the procedures match practice?
4. Sample check: about ten claims of the [cross-cutting synthesis](1-state-of-the-art/README.md) against the [verification notes](1-state-of-the-art/notes/2026-09-24/).
5. GPT-5.6 Sol + OmO case, needed to replay it (E5): OmO version, task, how the 4 h and the under 1 h were measured.

## Still to decide

1. Model v0 ([0002](decisions/0002-layered-file-based-model.md), proposed).
2. Scenario validity protocol ([0005](decisions/0005-scenario-validity.md), proposed).
3. First batch: E2 with its controls, with or without the OmO pilot (E5).
4. Run setup: where runs execute (your machine or this environment), which models and effort within the plans, a cap on the DeepSeek account.
5. Publishing: a documentation site built with [Docusaurus](https://github.com/facebook/docusaurus) for users, later for clients. When, and public or private?

## Caveats

- **Evidence.** More than half of the sources are unreviewed official documents, mostly from vendors (level C). Most 2026 figures are vendor figures.
- **Recent models.** Only the Artificial Analysis index compares the models released on 2026-09-22.
- **Agents.** Collection, verification, tightening and translation were done by agents. Check a sample before the paper.
- **Author bias.** The scenario and the model were designed by the same author; the second scenario addresses it.
