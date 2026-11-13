# Sources

Review and access date: 2026-11-13. A = peer-reviewed; B = preprint, public benchmark, or independent research; C = official/vendor source; D = community/press. Level describes publication status, not absence of commercial interests or certainty of a result.

`read = yes` means the original source's relevant methods, results, and qualifications were inspected, not merely its search snippet or a third-party summary. It does not mean every appendix was read. Version dates identify the actual text used; month-only dates are represented as an explicit calendar interval, without inventing a publication day. Source URLs also provide the lookup for the `[key]` citations in `sota/`.

| key | title and URL | date | type | level | read |
| --- | --- | --- | --- | --- | --- |
| lme | [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory — ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf); [dated author version v2](https://arxiv.org/html/2410.10813v2) | 2025-03-04 (v2; ICLR 2025 publication also verified) | Peer-reviewed benchmark; UCLA/Tencent/UCSD academic–industry research | A | yes |
| mab | [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions — MemoryAgentBench, v1](https://arxiv.org/html/2507.05257v1) | 2025-07-07 | Preprint and public benchmark; this row describes the read v1, not the later conference revision | B | yes |
| somem | [Can LLM Agents Organize Their Own Memory? — SoMem, v1](https://arxiv.org/html/2611.11929v1) | 2026-11-09 | Preprint; City University of Hong Kong/Tencent academic–industry research | B | yes |
| handoff | [Handoff Debt: The Rediscovery Cost When Coding Agents Take Over Interrupted Tasks, v1](https://arxiv.org/html/2606.02875v1) | 2026-06-01 | Preprint; controlled coding-agent takeover study | B | yes |
| reqmem | [Take It from Here: Evaluating Coding Agents on Project Takeover, v1](https://arxiv.org/html/2611.07307v1) | 2026-11-05 | Preprint and ReqMemBench benchmark; industry-affiliated authors include Upwork and Scale AI | B | yes |
| interrupt | [When Users Change Their Mind: Evaluating Interruptible Agents in Long-Horizon Web Navigation, v1](https://arxiv.org/html/2604.00892v1) | 2026-04-01 | Preprint and InterruptBench benchmark | B | yes |
| slop | [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks, v2](https://arxiv.org/html/2603.24755v2) | 2026-05-07 | Preprint and iterative coding benchmark; no later venue status assumed | B | yes |
| progress | [Progress Drift: Auditing False Progress in Long-Horizon LLM Agents](https://aclanthology.org/2026.aacl-short.22.pdf) | 2026-11-06–2026-11-10 (proceedings conference interval; exact publication day unspecified) | Peer-reviewed IJCNLP-AACL proceedings paper; ProgressBench and Progress Ledger | A | yes |
| scaling | [Towards a Science of Scaling Agent Systems, v3](https://arxiv.org/html/2512.08296v3) | 2026-04-08 | Preprint; Google/DeepMind-led academic–industry study; vendor-affiliated research claims | B | yes |
| kolab | [Kolab: Benchmarking Human-Agent Collaboration in Long-Horizon Workflows, v1](https://arxiv.org/html/2610.21109v1) | 2026-10-15 | Preprint; observational professional-workflow dataset and model evaluation | B | yes |
| metr25 | [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity — original report](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [paper v1](https://arxiv.org/html/2507.09089v1) | 2025-07-10 (report); 2025-07-12 (paper v1) | Independent randomized study; METR; original report and paper inspected | B | yes |
| metr26 | [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/) | 2026-02-24 | Independent follow-up research report; METR | B | yes |
| metr-survey26 | [Measuring the Self-Reported Impact of Early-2026 AI on Technical Worker Productivity](https://metr.org/blog/2026-05-11-ai-usage-survey/) | 2026-05-11 | Independent convenience-sample survey report; METR | B | yes |
| human-meta24 | [When Are Combinations of Humans and AI Useful?, v1](https://arxiv.org/html/2405.06087v1) | 2024-05-09 | Meta-analysis preprint; historical context; the later Nature publication was not accessible and is not the read text | B | yes |
| field25 | [The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf) | 2025-02-01–2025-02-28 (PDF dated to month only) | Working paper; company-run RCTs; Microsoft-affiliated coauthors and vendor-linked evidence | B | yes |
| anthropic-research25 | [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) | 2025-06-13 | Vendor engineering report; proprietary internal evaluation | C | yes |
| anthropic-harness25 | [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 2025-11-26 | Vendor engineering report; web-application development | C | yes |
| anthropic-harness26 | [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) | 2026-03-24 | Vendor engineering report; planner/generator/evaluator experiments | C | yes |

## Reading locations and limits

- `lme`: sections 3–5, including the oracle/full-history comparison, storage-granularity tradeoff, temporal retrieval, and reading-stage results; final conference title page verified.
- `mab`: sections 3–4, especially FactConsolidation and the per-competency comparison. The ICLR 2026 PDF returned a browser-verification page; therefore conclusions here explicitly use the accessible 2025-07-07 preprint and do not assume the final revision is identical.
- `somem`: sections 2–3 and 6, especially evidence-preserving updates, frozen-memory ablations, and judge/calibration limitations.
- `handoff`: sections 3–6 and limitations; matched takeover conditions, costs, note formats, and successor-dependent outcomes.
- `reqmem`: sections 3–5 and 7; requirement-state diagnostics, full/filtered-history and oracle comparisons, executable-subset limitations.
- `interrupt`: sections 2–4; update construction, lower-bound baseline, paired outcomes, and token/action tradeoffs. The no-interruption condition lacks the final update; it is not an equally informed full-specification control.
- `slop`: sections 2–3, especially hidden validation, metrics, iterative evaluation, and prompting results. The evaluated language track is Python.
- `progress`: sections 3–5, tables 3–4, and limitations; reporting accuracy, shared budgets, evidence-pointer ablations, and absence of an owner-oversight user study.
- `scaling`: setup, reported architecture comparisons, and section 5 limitations; version 3 replaces the older 180-configuration discovery description with 260 configurations. Dataset-level inference and small coding subsets limit universal claims.
- `kolab`: collection protocol, workflow analysis, and model-evaluation results; two recorded one-hour sessions per participant, with associations rather than randomized workflow interventions.
- `metr25`, `metr26`, `metr-survey26`: original methods, central results, population limits, and explicit warnings about selection and perception; the survey is not a causal replication of the RCT.
- `human-meta24`: results, moderator analysis, discussion, and eligibility/search methods in the accessible preprint. Nature HTML/PDF and PMC attempts were blocked; no final-publication-only claim is used.
- `field25`: abstract, introduction, experimental setting and estimand; output is completed tasks, and the preferred estimate is treatment-on-treated rather than a raw intention-to-treat effect.
- The three Anthropic reports: original engineering articles, including limitations, cost/budget disclosures, model differences, and changes to the harness. They report vendor observations, not independent proof of project-level efficiency.
