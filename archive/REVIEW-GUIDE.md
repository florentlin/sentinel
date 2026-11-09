# Review guide — 2026-10-03

Delete once the review is done; decisions go to `decisions/`.

## Recorded from the reviews of 2026-10-02 and 2026-10-03

- **English everywhere**, AI rules included ([0004](decisions/0004-english-everywhere.md)).
- **Hypotheses** ([problem statement](0-framing/problem-statement.md), v1.3): H1, H2, H3, H5, H6 and H7 approved. H4 changed: after a failed check, the decision model chooses between a retry at higher effort and stopping to report to the user; each harness gets the decision points it supports, nothing more. H8 added (pre-task skill selection).
- **Model v0 accepted** ([0002](decisions/0002-layered-file-based-model.md)). File growth: agents read bounded views, never whole files ([model v0](2-poc/model-v0.md#reading-and-growth)).
- **RQ7** asks how to measure the system built around a model, separately from the model; the [methodology](0-framing/methodology.md#measuring-a-system-around-a-model) answers it in general.
- **Scenario**: kept for now; alternatives may come from models of other families or from adapted client problems ([0003](decisions/0003-fictional-scenario-and-preregistration.md)).
- **Runs** ([run setup](2-poc/protocol.md#run-setup)): on the owner's machine; Claude Code and Codex on subscriptions, models chosen by the author; OpenCode with DeepSeek last, $30 cap; first batch: the E2 pilot, then E2; no OmO replay. The repository stays private.
- **Sandbox**: any change inside the repository is allowed; tools under test go to `sandbox/` or project scope and are removed afterwards ([AGENTS.md](AGENTS.md)).
- **Documentation site**: public Docusaurus site once the first results exist ([0006](decisions/0006-documentation-site.md)).
- **Data protection**: decided by the project owner; no blocker while the data is fictional.

## Next: contents to check

1. [Source hierarchy and supersession rule](2-poc/model-v0.md#source-hierarchy): do they match how the agency settles conflicts?
2. [Scenario ground truth](2-poc/scenario/ground-truth/README.md): would an agency project manager handle the 7 contradictions the same way?
3. The 5 [skills of the template](2-poc/template/.agents/skills/): do the procedures match practice?
4. Sample check: about ten claims of the [cross-cutting synthesis](1-state-of-the-art/README.md) against the [verification notes](1-state-of-the-art/notes/2026-09-24/).

## Still to decide

1. Scenario validity protocol ([0005](decisions/0005-scenario-validity.md), proposed).

## Next work

The [POC next steps](2-poc/README.md#next-steps): launcher, graders, E2 pilot.

## Caveats

- **Evidence.** More than half of the sources are unreviewed official documents, mostly from vendors (level C). Most 2026 figures are vendor figures.
- **Recent models.** Only the Artificial Analysis index compares the models released on 2026-09-22.
- **Agents.** Collection, verification, tightening and translation were done by agents. Check a sample before the paper.
- **Author bias.** The scenario and the model were designed by the same author; the second scenario addresses it.
