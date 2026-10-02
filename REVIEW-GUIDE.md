# Review guide — 2026-10-02

Delete once the review is done; decisions go to `decisions/`.

## Recorded from the review of 2026-10-02

- **English everywhere**, AI rules included ([0004](decisions/0004-english-everywhere.md)). The repo was translated on 2026-10-02, paths included.
- **Data protection** (providers, accounts, EU residency): decided by the project owner. No blocker for the POC, which uses fictional data.
- **Approved as written:** H2, H6, H7. H1: agent split and measure approved; the coordination mechanism was explained.
- **Second scenario:** drawn from real agency material and written by someone other than the model's author.
- **Framing v1.2** drafts the requested changes, to be confirmed ([problem statement](0-framing/problem-statement.md)): RQ7 scoped to this project; H4 names when the decision model is called; H5 relies on an existing benchmark; H8 tests a pre-task search for existing skills.

## Next: contents to check

1. [Source hierarchy and supersession rule](2-poc/model-v0.md#source-hierarchy): do they match how the agency settles conflicts?
2. [Scenario ground truth](2-poc/scenario/ground-truth/README.md): would an agency project manager handle the 7 contradictions the same way?
3. The 5 [skills of the template](2-poc/template/.agents/skills/): do the procedures match practice?
4. Sample check: about ten claims of the [cross-cutting synthesis](1-state-of-the-art/README.md) against the [verification notes](1-state-of-the-art/notes/2026-09-24/).
5. GPT-5.6 Sol + OmO case, needed to replay it (E5): OmO version, task, how the 4 h and the under 1 h were measured.

## Still to decide

1. Framing v1.2 and model v0 ([0002](decisions/0002-layered-file-based-model.md), proposed).
2. Scenario validity protocol ([0005](decisions/0005-scenario-validity.md), proposed), and what it needs: an anonymized real project history for the second scenario, 3 to 5 practitioners for the realism panel, 2 for the blind re-solve.
3. First batch: E2 with its controls and external probes, with or without the OmO pilot (E5).
4. API keys and a spending cap ([protocol](2-poc/protocol.md#to-decide-before-launching)).
5. Publishing: a documentation site built with [Docusaurus](https://github.com/facebook/docusaurus) (owner's suggestion, 2026-10-02) for users, later for clients. When, and public or private?

## Caveats

- **Evidence.** More than half of the sources are unreviewed official documents, mostly from vendors (level C). Most 2026 figures are vendor figures.
- **Recent models.** Only the Artificial Analysis index compares the models released on 2026-09-22.
- **Agents.** Collection, verification, tightening and translation were done by agents. Check a sample before the paper.
- **Author bias.** The scenario and the model were designed by the same author; the second scenario addresses it.
