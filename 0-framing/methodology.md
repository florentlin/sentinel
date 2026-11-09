# Methodology

## Phases

| Phase | Deliverable | Exit criterion |
|---|---|---|
| 1. State of the art | Synthesis per axis, tool catalog, source registry | Each RQ has its findings, options and open questions; hypotheses revised |
| 2. POC | Model v0, reference scenario, experiments | Hypotheses tested according to the protocol below |
| 3. Paper | Rigorous documentation | Cross-review; reproducible results |

## Sources and evidence level

| Level | Type |
|---|---|
| A | Peer-reviewed publication |
| B | Preprint, public benchmark, open data, independent research |
| C | Official source, not peer-reviewed: vendor documentation or blog (interested party), regulator, foundation, official text |
| D | Community, press, experience report |

A finding that rests only on C or D sources is flagged as such. A figure read only in a search engine summary is verified against the primary source before entering the paper.

## Evaluation protocol

Details and experiment plan in the [POC protocol](../archive/2-poc/protocol.md). Foundations: [A7](../1-state-of-the-art/a7-evaluation.md).

- **Tasks**: fictional reference scenario ([`2-poc/scenario/`](../archive/2-poc/scenario/)) with ground truth, then 20 to 50 tasks drawn from real tickets, anonymized. Subsets of existing public benchmarks add external validity and a difficulty range.
- **Held out**: the model is tuned on the first scenario only. The second scenario and the public benchmark subsets serve for evaluation only, against overfitting.
- **Paired conditions**: only one variable changes at a time; model and effort fixed; ablation of one component at a time.
- **Trials**: 3 to 5 per task and per condition; first-trial success and stability over k trials; confidence intervals on paired differences. A gap of less than 3 points is treated as noise.
- **Metrics**: success, cost per successful task (and p90), tokens (fixed share and cached share), wall-clock time, human interventions, information-related errors (missed contradiction, outdated information used).
- **Grading**: deterministic graders first. An LLM judge can supplement them, calibrated against human ratings and with an "unknown" option. A share of the cases is checked by hand.
- **Replay**: the suite is replayed with each new model or major tool version.

## Measuring a system around a model

The answer to RQ7. A system is everything around the model that the team controls: harness, instructions, skills, tools, project state, workflow, decision points. Its quality is its effect on outcomes with the model fixed, against a reference system. That effect depends on the model and on task difficulty ([A1](../1-state-of-the-art/a1-coordination.md), [A7](../1-state-of-the-art/a7-evaluation.md) finding 7), so it is reported as a profile, not as a single score.

1. **Reference.** The same harness, bare, with a one-line `AGENTS.md` (condition B0 of the protocol).
2. **Tasks.** Three strata: public tasks with difficulty labels (Terminal-Bench, SWE-bench Verified); project work with evolving information (the scenarios); real agency tickets.
3. **Models.** At least two of different capability, such as a low-cost open model and a frontier model; the same model on several harnesses when possible.
4. **Runs.** System and reference on the same tasks, at least 3 trials each; paired differences, with confidence intervals clustered by task.
5. **Lift profile.** Per model and per stratum: difference in success (first trial, all trials), cost per successful task, time, human interventions and information errors; plus the fixed context overhead measured by the [capture bench](../archive/2-poc/capture/).
6. **Attribution.** Removing one component at a time shows which components carry the lift.
7. **Durability.** Replayed with each new model; a component whose lift falls to zero or below is removed (H5).

The procedure applies to any system: model v0, an overlay such as OmO or BMAD, a client's setup.

## Principles

- The field changes monthly: every finding is dated; the state of the art is reviewed at each major release.
- Each component of the model is a hypothesis, recorded in a register (hypothesis, date, model, ablation result) and reassessed.
- No real client data enters the repo; the reference scenario is fictional.
- The repo is its own first testbed: its conventions apply the hypotheses under study.
- The method is general (any system around any model); the first tasks come from the agency's projects.
