# RQ3 — How should net efficiency, quality and reliability be assessed across sessions? (core)

Cutoff and access date: 2026-11-13. The answer is conditional: measured task time, repository activity, shipped output and dependable completion are different outcomes. Randomized and longitudinal studies disagree on the direction or size of apparent productivity gains, while addressing different populations, tools and outcome measures. None of the selected studies directly estimates net benefit for one part-time owner managing a changing project across sessions. [E01, E02, E03, E04, E11, E12]

**Assessment proposal:** use accepted project outcomes per total owner attention, subject to explicit quality and reliability requirements. Keep elapsed delivery time and monetary cost alongside that measure. The framework below is an original synthesis to guide later investigation, not a validated instrument or an experiment performed in this review. Its motivation is the mismatch between the outcomes measured in existing studies. [E01, E03, E04, E11]

## F3.1 — Productivity estimates depend on the denominator, counterfactual and observation window

The following findings should remain separate rather than being averaged into a universal acceleration factor. Random assignment supports a stronger causal interpretation within the studied setting; a larger observational panel can reveal longer trajectories without eliminating selection or calendar effects. [E01, E03, E04, E11]

| Dated evidence | What was measured | Interpretation and boundary |
| --- | --- | --- |
| **2025-07-12:** METR preprint, 16 experienced developers and 246 tasks in familiar open-source repositories. | Randomized AI access increased task completion time by 19%, although participants retrospectively estimated that it saved time. Developer time included work after review; external reviewers' labor was not the outcome. | Evidence against equating perceived speed with measured benefit in the studied mature-repository setting. It does not establish the effect of later tools. [E01] |
| **2026-02-24:** METR follow-up update. | Later estimates suggested an 18% time reduction for returning developers and 4% for new recruits, with confidence intervals spanning zero. | The authors report participation/task-selection problems and difficulty measuring concurrent work, and do not regard these as reliable current effect estimates. This is suggestive counterevidence to the earlier slowdown, not a clean reversal. [E02] |
| **2026-02-27:** peer-reviewed report of three corporate field experiments, 4,867 developers. **Vendor-affiliated evidence:** Microsoft researchers are coauthors. | Randomized access to earlier coding assistance; pooled instrumental-variable estimate of 26.08% more completed weekly tasks among induced adopters. | An output effect, not 26.08% fewer working hours. The trials concern earlier assistance and corporate workflows; quality proxies were incomplete and mixed. [E03] |
| **2026-09-06:** *Writing Code vs. Shipping Code*, revised working paper. | In a large matched observational panel, synchronous-agent adoption was associated at weeks 21–30 with 153.2% more commits but 19.8% more releases. | More visible activity need not translate proportionally into shipped output. Comparison with developers observed a year earlier introduces calendar assumptions; actual owner attention was not measured. [E04] |
| **2026-11-10:** 28-month panel of 802 developers; 564 in the estimation sample. | Preferred calendar-controlled estimate: approximately 1.46× authored PRs per developer-month at observed usage. PR volume per active reviewer roughly doubled, a workload proxy rather than review hours. Coverage with a written human comment fell from 39% to 21%, without directly measuring review quality. | One favorable company; nonrandom adoption and associative accumulated-use effects. PR counts omit value and longer-term quality costs. [E11] |

**E11 version boundary:** [v1, 2026-07-02](https://arxiv.org/html/2607.01904v1) and [v3, 2026-11-10](https://arxiv.org/html/2607.01904v3) both report 1.46×; approximately 42% pooled and 12% decomposed adoption estimates differ by specification. V1's “reverted” outcome becomes “is a revert” in v3, which cannot establish lower subsequent reversal risk. Both versions remain under one source key. [E11]

**Inference for the owner:** a study can correctly report higher throughput while leaving net attention savings unknown. The practical question is whether accepted work grows after accounting for briefing, correction and verification. A comparison must specify the task family, baseline expertise, codebase maturity, tool generation and quality requirement before interpreting an effect. These are proposed comparison conditions, not a claim that one study identifies their independent contributions. [E01, E03, E04, E11]

## F3.2 — Downstream quality evidence is mixed and narrower than “technical debt”

On **2026-06-09**, the peer-reviewed *Echoes of AI* study reported no detected disadvantage in subsequent evolution time or quality when fresh developers worked on AI-assisted versus human-written code. Its second phase randomized the inherited code; initial assistant use was self-selected. This was a small application and a limited handoff, with uncertain effect estimates. Absence of a detected difference does not establish long-term equivalence. [E05]

The final MSR paper, presented at the conference beginning **2026-04-13**—publication day not independently verified—found post-adoption increases in static complexity for both agent-first and IDE-first projects. Commit gains depended on prior adoption category. Its repository study used adoption proxies and six months of follow-up, not direct developer time or production-defect measurement. Thus it raises a maintenance concern without demonstrating a specific future repair cost. [E06]

**E06 version boundary:** [v1, 2026-01-20](https://arxiv.org/html/2601.13597v1) reports 167 IDE-first repositories and a 35.21% complexity increase; the final conference paper above reports 117 and 42.87%. These are estimates from revised cohorts within one work, not independent replications. Both remain visible; neither figure is silently substituted for the other. [E06]

A peer-reviewed **2026-10-05** study followed 669 developer–repository pairs. Some documentation/testing changes survived comparative analysis. Faster reviews and less discussion appeared in simple before/after comparisons, but none of four review effects remained significant against controls. This complicates a universal claim that agents cause superficial review; it does not negate the enterprise-specific review bottleneck above. Both are observational, with different units and counterfactuals. [E13, E11]

**Retained tension:** the handoff experiment's null finding and repository complexity increases address different aspects of maintenance. Neither should erase the other. For later assessment, separate immediate acceptance, subsequent changeability, escaped defects and owner understanding; treat each as an outcome requiring its own evidence. [E05, E06]

## F3.3 — Capability, repeatability and unattended progress require separate evidence

The **2026-06-02** accepted manuscript of *Towards a Science of AI Agent Reliability*, subsequently published at ICML 2026, evaluates 15 models using repeated runs, perturbations and injected faults. Its four dimensions—consistency, robustness, predictability and safety—do not improve uniformly with aggregate task success. The evaluation uses two benchmark families and particular scaffolds, so it does not establish reliability across arbitrary workflows. A best attempt and dependable repeated completion answer different questions. [E12]

METR's dashboard, last updated **2026-09-08** and explicitly no longer actively updated, defines a time horizon through human task duration at a fitted success probability. This is a difficulty measure, not elapsed agent autonomy or hours returned to an owner. Its tasks are comparatively self-contained and low-context; the page warns that estimates above 16 hours are unreliable with that task suite. A long horizon therefore cannot certify successful recovery after several real project sessions. [E08]

**Inference:** a project assessment should distinguish successful completion, variation between attempts, recovery after interruption and detection of failure. Averaging these into one capability score could conceal the condition that makes delegation unusable for this owner. The proposed separation extends benchmark concerns to the project setting; its thresholds remain unvalidated. [E08, E12]

## F3.4 — Benchmark results require a cost boundary and a trustworthy evaluator

The **2024-07-01** *AI Agents That Matter* preprint demonstrates why accuracy alone is inadequate: simpler approaches can compete with more elaborate agents once cost is considered, and fixed optimization costs can change which approach is economical. It also identifies holdout and reproducibility weaknesses. These are methodological lessons, not a ranking of 2026 systems or evidence that extra agent roles never help. [E07]

**Vendor-reported audit, 2026-02-23:** OpenAI found test defects in a selected difficult subset of SWE-bench Verified and reported contamination evidence; it recommended SWE-bench Pro instead. **Vendor-reported update, 2026-07-08:** OpenAI then reported substantial problems in Pro and explicitly withdrew that recommendation. These audits were not independent replications, and the selected-sample Verified defect rate must not be generalized to the whole suite. The dated reversal is retained. [E09, E10]

**Inference:** benchmark choice is itself revisable. A later project evaluation should preserve the evaluator version, acceptance rubric, hidden-test status where available, and reasons for rescoring. Passing a flawed test or producing a plausible reviewer narrative cannot by itself establish useful completion. [E07, E09, E10]

## F3.5 — Proposed project-level measurement framework

The following is an **original, unvalidated proposal** for the part-time-owner situation. No instrumentation, benchmark run or POC has been implemented here. It combines the preceding distinctions without asserting that the literature has tested this complete design. [E01, E04, E07, E08, E11, E12]

**Unit of assessment.** Define a milestone as an accepted outcome plus its supporting artifacts, outstanding issues and later corrections. Give it a stable identifier and a versioned goal. A session is an observation interval within that milestone, not a new independent success. Specify the acceptance conditions before evaluating an attempt; retain the initial conditions when requirements change, while recording the new version separately. This allows a later reader to distinguish legitimate new work from repair of an earlier failure. The choice of unit is a proposal motivated by the gap between activity and delivered output. [E04, E11]

| Proposed dimension | What the owner would record | Interpretation rule |
| --- | --- | --- |
| **Total attention** | Active minutes spent on setup, briefing, steering, verification, repair, and resuming or reconciling prior sessions. | Count each minute once. Include abandoned attempts and work moved into later sessions. |
| **Elapsed delivery** | Start, acceptance and reopening timestamps; unattended running; waiting for the owner's next available slot. | Report calendar delay separately from active attention. Parallel agent runtimes are not additive owner hours. |
| **Accepted value** | Milestones accepted against the current rubric; scope and difficulty notes; rejected or deferred deliverables. | Do not substitute tokens, lines, commits or messages for accepted outcomes. |
| **Quality and changeability** | Acceptance failures, escaped errors, severity, subsequent repairs, and effort needed for a later change. | Keep the observation window explicit; an unobserved future cost is unknown, not zero. |
| **Continuity** | Resume time, missing rationale, contradictions discovered, obsolete instructions acted upon, and losses during handoff. | Attribute these to the milestone and session boundary; distinguish changed requirements from forgotten requirements. |
| **Reliability and intervention** | Attempts, successful completions, interventions, recoveries, undetected failures and budget overruns. | Report the distribution and consequential failures, not only the best successful run. |
| **Resource cost** | Subscription/API/infrastructure charges, configuration effort, and repeated-run costs. | Show fixed and variable costs separately; use actual charges and dated configurations. |

The table is a proposed ledger, not a list of empirically validated indicators. Its design responds to unmeasured time in output studies, review burden, maintenance uncertainty, reliability variation and cost-sensitive evaluation. [E03, E04, E05, E07, E11, E12]

For a comparable accepted outcome, calculate the proposed quantity:

`net attention saving = baseline owner attention − assisted owner attention`

Use measured baseline attention when it exists. If the baseline is an estimate, label the result as a scenario and show a plausible range; do not convert confidence in the estimate into a measured gain. Report both the absolute minutes and the proportion of baseline attention. A small positive percentage on a tiny task and a large absolute saving on a difficult milestone answer different planning questions. This calculation is an accounting proposal, not an effect estimated by the reviewed sources. [E01, E03, E04]

For monetary comparison, optionally use `tool and infrastructure cost + owner attention × an explicitly chosen hourly value`. Preserve the unpriced attention measure alongside it. Amortize setup over an explicit number of expected milestones and show what happens if fewer milestones occur. Do not hide failed trials or abandoned configurations outside the cost boundary. This is a proposed adaptation of the distinction between fixed and variable agent costs. [E07]

At each session boundary, the proposed record would link the active goal version, authoritative inputs, decisions, unresolved conflicts and accepted artifact. A reopening would carry a reason: changed scope, new evidence, ordinary continuation, or correction. This should make the cost of renewed understanding visible without treating every change as a failure. Whether maintaining such a record saves more attention than it consumes remains a research question; the selected longitudinal and benchmark studies do not establish that balance. [E05, E08, E11]

For the owner's later adoption decision, choose an attention budget and minimum acceptance conditions in advance. Consider continued use only if the observed benefit survives review and repair, including a declared follow-up period. A calendar-time improvement may still be useful when attention is unchanged; label that as a different benefit. Where quality consequences are unacceptable, keep a separate veto criterion rather than trading them against a mean time saving. These are proposed decision rules, not published universal thresholds. [E01, E05, E11, E12]

## F3.6 — What remains unknown, and what a later study must discriminate

The selected corpus is concentrated on software work. Corporate panels, open-source maintenance and clean benchmark tasks do not directly establish effects for a part-time owner doing research, planning and stakeholder coordination. Nor do higher output, unchanged short-term handoff performance or stronger benchmark capability establish positive net project value. These are limits on transfer from the evidence assembled here, not evidence that benefits are absent. [E01, E03, E05, E08, E11]

Three distinctions deserve priority in later research. First, separate model improvement from accumulated user experience and workflow redesign; observational adoption studies cannot fully isolate them. Second, measure attention and delayed corrections alongside accepted outcomes, rather than inferring them from activity. Third, evaluate continuity after interruption and genuinely changed evidence, not simply repeated independent tasks. Existing studies motivate these questions but leave this combined project-level assessment unresolved. [E02, E04, E05, E08, E11, E12]

**Practical inference:** the evidence supports conditional, measured delegation and an explicit review budget. It does not support promising a universal productivity multiplier, inferring durable quality from passing tests, or translating a benchmark time horizon into unsupervised project duration. For this owner, the decisive unresolved quantity is the attention required to obtain and preserve an acceptable result across sessions. [E01, E04, E05, E08, E09, E10, E11, E12]
