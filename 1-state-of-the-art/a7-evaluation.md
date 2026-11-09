# A7 — Evaluation

> **RQ7** — How to measure the quality of the system built around a model (harness, instructions, skills, tools, workflow), separately from the model?
>
> Reviewed: 2026-10-02 · Notes: [a6-a7 §5](notes/2026-09-23/a6-a7-durability-evaluation.md), [tools §6](notes/2026-09-23/tools-ecosystem.md), [verification](notes/2026-09-24/check-a6-a7-durability-evaluation.md), [benchmarks, 2026-10-02](notes/2026-10-02/benchmarks-and-skill-reuse.md)

## Findings

1. **Efficiency has several dimensions**:
   - success (first-trial success, stability over k trials);
   - quality (defects, rework);
   - cost per successful task;
   - wall-clock time;
   - human attention (interventions, minutes of supervision).

   A single metric misleads. [anthropic-2026-evals, kapoor-2026-hal — A/C]
2. **Public benchmarks measure our case poorly.**
   - SWE-bench Verified is saturated and contaminated: of 138 audited problems, which models often fail, at least 59.4% are defective. OpenAI has not used it since 2026-02-23 and recommends SWE-bench Pro.
   - Terminal-Bench has become continuous: 4.0 (2026-08) removes saturated tasks.
   - GDPval (OpenAI, 2025-10) grades non-code deliverables, but one-off and fully specified ones, across 44 occupations including project management. No benchmark covers project work over time: briefs, specs, UX, content, changing information.

   [openai-2026-swebench — C; swebench-leaderboard, tbench-2026 — B; gdpval-2025 — A]
3. **Perception and measurement diverge.**
   - METR 2025: experienced developers, measured 19% slower with AI, believed they were 20% faster.
   - METR 2026: redesigned protocol, because 30 to 50% of developers did not submit some tasks that they refused to do without AI; raw figures inconclusive.
   - DORA 2025: AI adoption is associated with more throughput, but also more instability; it "amplifies what's already there."
   - At Anthropic, the reported gain reaches +50%, but most respondents can fully delegate only 0 to 20% of their work.

   [metr-2025-rct, metr-2026-uplift, dora-2025, anthropic-2025-internal — B/C]
4. **The methodological rules are known.**
   - Start with 20 to 50 tasks drawn from real failures.
   - Prefer deterministic graders; calibrate any LLM judge against human ratings, with an "unknown" option.
   - Read the transcripts.
   - Distinguish success in k trials (pass@k) from success on each of the k trials (pass^k).
   - Statistics: paired differences, standard errors clustered by task (sometimes more than triple the naive errors), confidence intervals, power analysis.

   [anthropic-2026-evals, anthropic-2024-stats — C]
5. **Documented pitfalls:**
   - infrastructure noise (1.5 to 6 points) and non-determinism;
   - more reasoning effort does not improve accuracy in 21 of 36 combinations (HAL);
   - LLM judge biases: position, verbosity, preference for their own outputs;
   - a reviewer tasked with finding defects most often reports some, even on correct work;
   - cheating agents: up to 9% of trials disqualified per submission on Terminal-Bench; no reliable METR horizon for GPT-5.6 Sol.

   [kapoor-2026-hal, zheng-2023-judge — A; metr-2026-gpt56sol, tbench-2026 — B; anthropic-2026-infra-noise, claudecode-bestpractices — C]
6. **Tools exist, but measurements across platforms remain heterogeneous.**
   - Harbor evaluates agents such as Claude Code, Codex CLI or OpenHands in parallel sandboxes.
   - Inspect (UK AISI) announces more than 200 evaluations, 171 in the catalog (2026-09-24).
   - `claude plugin eval` compares a configuration to a baseline without plugins.
   - Claude Code's OpenTelemetry export attributes approximate costs by skill, plugin and subagent type, but anonymizes custom agents and third-party plugin skills.
   - For other tools, ccusage reads the cost from local logs or, failing that, estimates it from public prices.

   [harbor, inspect, claudecode-plugins, claudecode-otel — C; ccusage — D]

7. **Difficulty-graded benchmarks exist and run with the three CLIs.** Terminal-Bench 2.0 labels its 89 tasks easy (4), medium (55) or hard (30), with expert time estimates; SWE-bench Verified labels its 500 by fix time (194 under 15 minutes, 261 under an hour, 42 under 4 hours, 3 above). Both run in Harbor with Claude Code, Codex and OpenCode. The easy tiers are near the ceiling (the best public run solves 89% of the easy SWE-bench Verified problems), and the hard ones mix difficulty with defects. No published study ablates harness components by task difficulty; gains are stratified by model capability only: planning raises the accuracy of weaker models and only cuts the cost of stronger ones. [merrill-2026-terminalbench — A; openai-swebench-verified, swebench-leaderboard, fan-2026-harnessdesign, li-2026-clawsbench — B; harbor — C]
8. **A hand-written benchmark earns validity through procedure.** A review of 445 benchmarks finds convenience sampling in 27% and statistical tests in 16%; in agentic benchmarks, trivial agents can score (38% on τ-bench for an agent that does nothing). Practices that address this: real artifacts, realism rated by practitioners (90% "realistic or better" for CRMArena), blind re-solving by a second expert, control agents, held-out sets. [bean-2025-constructvalidity, zhu-2025-abc, huang-2025-crmarena — A; anthropic-2026-evals — C]

## Adopted internal protocol

Taken up in the [methodology](../0-framing/methodology.md) and the [POC protocol](../archive/2-poc/protocol.md).

| Step | Content |
|---|---|
| Tasks | 20 to 50, from real tickets or the reference scenario; acceptance criterion executable or validated by two experts; a private subset |
| Conditions | Paired, model and effort fixed; ablation of one component at a time; then crossing with 2 or 3 models |
| Trials | 3 to 5 per task and condition; first-trial success and stability over k trials; gap under 3 points treated as noise |
| Metrics | Success, cost per success, tokens (share of system prompt and tools), wall-clock time, human interventions, rework, defects, blind-rated quality |
| Grading | Deterministic graders first; LLM judge calibrated on 20 to 30 human ratings; human check of 10 to 20% of cases |
| Infrastructure | Containers with fixed resources; traces retained |
| Cadence | Suite rerun for each new model or major tool version |

## For the POC

- **Measure human attention**: interventions and minutes, recorded consistently.
- **Validate the scenario before trusting it**: practitioner panel, blind re-solve, control agents, held-out second scenario ([decision 0005](../archive/decisions/0005-scenario-validity.md)).
- **H5 on public tasks**: Terminal-Bench 2.x and SWE-bench Verified through Harbor; "easy" also defined per model by its baseline pass rate.
- **Evaluate non-code deliverables** with internal rubrics, a calibrated LLM judge and blind rating.
- **Measure shared awareness between roles** ([A1](a1-coordination.md)): ask an agent about the state of the others, count expectation errors.
