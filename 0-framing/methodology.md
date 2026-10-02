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

Details and experiment plan in the [POC protocol](../2-poc/protocol.md). Foundations: [A7](../1-state-of-the-art/a7-evaluation.md).

- **Tasks**: fictional reference scenario ([`2-poc/scenario/`](../2-poc/scenario/)) with ground truth, then 20 to 50 tasks drawn from real tickets, anonymized. Subsets of existing public benchmarks add external validity and a difficulty range.
- **Held out**: the model is tuned on the first scenario only. The second scenario and the public benchmark subsets serve for evaluation only, against overfitting.
- **Paired conditions**: only one variable changes at a time; model and effort fixed; ablation of one component at a time.
- **Trials**: 3 to 5 per task and per condition; first-trial success and stability over k trials; confidence intervals on paired differences. A gap of less than 3 points is treated as noise.
- **Metrics**: success, cost per successful task (and p90), tokens (fixed share and cached share), wall-clock time, human interventions, information-related errors (missed contradiction, outdated information used).
- **Grading**: deterministic graders first. An LLM judge can supplement them, calibrated against human ratings and with an "unknown" option. A share of the cases is checked by hand.
- **Replay**: the suite is replayed with each new model or major tool version.

## Principles

- The field changes monthly: every finding is dated; the state of the art is reviewed at each major release.
- Each component of the model is a hypothesis, recorded in a register (hypothesis, date, model, ablation result) and reassessed.
- No real client data enters the repo; the reference scenario is fictional.
- The repo is its own first testbed: its conventions apply the hypotheses under study.
- The method serves the agency's projects (RQ7); it does not aim to be a general benchmark.
