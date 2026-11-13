# RQ5 (secondary): How long can agents work unattended, how do errors build up, and which control practices keep long work reliable?

Status on 2026-11-13: supported for "unattended output needs independent checking" and for "single runs overstate reliability" [metr2026mergeable, slopcodebench2026, yao2024taubench, backlund2025vending]; weak for specific harness designs, which are vendor claims [anthropic2026harnessdesign].

A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, for example the count of runs without tests in [staleinstr2026]; re-check it against the PDF before reuse.

## Short answer

- The task length that agents complete at 50% success doubles every few months, but that measure is not unattended working time, and at 80% success the length is 4 to 6 times shorter [kwa2025horizon, metr2026thlimits].
- Judged by maintainers instead of tests, one model's horizon drops from about 50 to about 8 minutes [metr2026mergeable].
- Over long work, small errors compound, a model's own earlier errors raise later ones, and code quality erodes step by step [sinha2025illusion, slopcodebench2026].
- Practices with some evidence: plan first and review each change (observed in experienced developers), tests plus independent review, small increments [huang2025control, metr2025holistic].
- Planner and evaluator harnesses are vendor claims whose value changed from one model generation to the next [anthropic2026harnessdesign].

## Findings

### How long

- F5.1 Time horizon (NeurIPS 2025, first posted 2025-03-18, version 4 of 2026-07-10; 170 tasks): the human task length that models complete with 50% success doubled about every 207 days (95% CI 166 to 240) between 2019 and 2025; at 80% success the lengths are 4 to 6 times shorter; models do worse on tasks rated as messier; "time horizon is always measured relative to a domain, task distribution, and human baseliners' level of skill" [kwa2025horizon].
- F5.2 Revised suite (METR, 2026-01-29; 228 tasks): doubling time of 131 days since 2023 and 89 days since 2024 (196.5 days over all years); Claude Opus 4.5 at 320 minutes (95% CI 170 to 729) and GPT-5 at 214 minutes; only 5 of the 31 tasks of 8 hours or more have a measured human time [metr2026th11].
- F5.3 What the measure is not (METR note, 2026-01-22): "Time horizon is not the length of time AIs can work independently"; it is the amount of serial human work replaced at 50% success; error bars are about a factor of 2 each way; horizons for visual computer use are 40 to 100 times lower than for software; "Doubling the time horizon does not double the degree of automation"; some tasks need success above 98% to be worth automating; the suite has no multi-turn work with people [metr2026thlimits].
- F5.4 Judged by maintainers, shorter still (METR note, 2026-03-10): for one model the horizon is about 50 minutes when scored by tests and about 8 minutes when scored by maintainers' willingness to merge [metr2026mergeable].
- F5.5 Vendor claim (Anthropic usage data, 2026-02-18): the median turn of its coding agent lasts about 45 seconds; the longest 0.1% of turns grew from under 25 to over 45 minutes between late 2025 and early 2026; in internal use, human interventions per session fell from 5.4 to 3.3 during the second half of 2025 [anthropic2026autonomy].

### How errors build up

- F5.6 Compounding and self-conditioning (ICLR 2026, first posted 2025-09-11; synthetic task that isolates execution): small gains in per-step accuracy "can compound into exponential improvements" in achievable task length; accuracy at later turns falls as more of the model's own earlier errors sit in the context; "Self-conditioning does not reduce by just scaling the model size"; reasoning before answering removes most of the effect (one reasoning model ran 2,176 steps in one turn, while models without reasoning failed beyond about six) [sinha2025illusion].
- F5.7 Long-run coherence (Vending-Bench, 2025-02-20; simulated small business, 5 runs per model): "All models exhibit very high variance across their five runs"; the best model averaged 2,217.93 USD of net worth with a worst run at 476.00 USD, against 844.05 USD for one human run; runs derail from one misread fact, such as a delivery date, into loops; the authors find "no clear correlation between failures and the point at which the model's context window becomes full" [backlund2025vending].
- F5.8 Reliability over repeats (τ-bench, ICLR 2025, first posted 2024-06-17): the pass^k measure is the chance that all k trials of a task succeed; one frontier model of 2024 succeeded on fewer than 50% of tasks, and on fewer than 25% of retail tasks in all of 8 trials [yao2024taubench].
- F5.9 Erosion over iterations (SlopCodeBench, first posted 2026-03-25; 36 problems extended over 196 checkpoints, 15 models): "no agent fully solves any problem end-to-end, and the best agent passes 14.8% of checkpoints"; structural erosion rises in 77% of trajectories and verbosity in 75.5%; agent code is "2.3x more verbose and 2.0x more eroded" than 473 human repositories; the core pass rate falls from 64.6% to 35.5% as problems progress; quality instructions lower the starting level "by up to a third, without affecting degradation rates" [slopcodebench2026].
- F5.10 Vendor claim (Cursor, 2026-01-14): in runs with hundreds of agents, "Agents occasionally run for far too long", and periodic fresh starts are still needed against drift [cursor2026scaling].

### Control practices

- F5.11 Plan, small steps, review (2025-12-16; 13 observed sessions and 99 survey answers): experienced developers "plan before implementing and validate all agentic outputs"; 9 of 13 reviewed every agent change; they hand over a median of 1.8 plan steps per prompt [huang2025control].
- F5.12 Tests are necessary and not sufficient: none of 15 reviewed agent pull requests was mergeable as submitted (2025-08-13), and about half of test-passing ones would not be merged (2026-03-10); the gaps are in test coverage, documentation, formatting and code quality [metr2025holistic, metr2026mergeable].
- F5.13 Vendor claim (Anthropic, 2026-02-05): in a 16-agent build, a strict test suite acted as the arbiter of progress, a pipeline of checks was added because new work "frequently broke existing functionality", and the author warns that "it is easy to see tests pass and assume the job is done" [anthropic2026ccompiler].
- F5.14 Vendor claim (Anthropic, 2026-03-24): a planner turns a short request into a specification, a generator builds, and a separate evaluator tests the running result against criteria agreed before each sprint; "Out of the box, Claude is a poor QA agent"; the harness cost about 20 times more than a single agent (200 against 9 USD); with the following model generation the sprint structure was removed and the evaluator reduced to one final pass [anthropic2026harnessdesign].
- F5.15 Vendor claim (Anthropic, 2025-11-26): one feature per session, a feature list in which only the pass status may change, a progress file, a commit at the end of each session, and end-to-end tests through browser automation, which "dramatically improved performance" (no figure given) [anthropic2025harness].
- F5.16 Specifications before code (practitioner report, 2025-10-15; hands-on trial of three tools): three levels (spec-first, spec-anchored, spec-as-source); for a small bug one tool produced 4 user stories with 16 acceptance criteria, "like using a sledgehammer to crack a nut"; reviewing generated specifications was heavier than reviewing code; agents did not always follow them [bockeler2025sdd].
- F5.17 Control documents can turn against the work (2026-11-06): an outdated test command in an instruction file was used in 78 of 80 runs, †in 64 of them no test ran at all, and †task success did not change [staleinstr2026].

## Contradictions (both versions kept, dated)

- C5.1 Horizon of one model: 4 hours 49 minutes with a 95% CI from 1 hour 49 minutes to 20 hours 25 minutes (note of 2026-01-22, first suite) against 320 minutes with a CI of 170 to 729 minutes (2026-01-29, revised suite) [metr2026thlimits, metr2026th11].
- C5.2 Doubling time: about 207 days over 2019 to 2025 (first posted 2025-03-18) against 131 days since 2023 and 89 days since 2024 (2026-01-29) [kwa2025horizon, metr2026th11].
- C5.3 Test-passing work: none of 15 mergeable (2025-08-13) against about half mergeable (2026-03-10); the second note calls the two studies "not strictly comparable" (patches of about 17 lines against more than 500) [metr2025holistic, metr2026mergeable].
- C5.4 Is a full context window the cause of derailment? No clear link in the simulated business (2025-02-20); performance falls as input grows in controlled tests (vendor claim, 2025-07-14) [backlund2025vending, chroma2025contextrot].
- C5.5 How much harness: sprint contracts and context resets were needed for one model generation and removed for the following one (vendor claim, 2026-03-24), while the post of 2025-11-26 presents one feature per session as the rule (vendor claim) [anthropic2026harnessdesign, anthropic2025harness].

## Gaps

- The time-horizon tasks leave out multi-session work and work with people, so no horizon exists for project work [metr2026thlimits].
- Planner and evaluator harnesses, progress files and sprint contracts have no independent measurement; the published figures are vendor claims from single runs [anthropic2026harnessdesign, anthropic2025harness].
- No controlled study of spec-driven tools was read in this run; the one source read is a practitioner trial [bockeler2025sdd].
- Success rates near 99% cannot be estimated without much larger benchmarks, although some tasks need them [metr2026thlimits].
