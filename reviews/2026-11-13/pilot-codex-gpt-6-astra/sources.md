# Source register

Accessed and assessed on 2026-11-13. Keys in brackets throughout the review resolve to this table. Each row is one retained source; alternate links in a row identify versions or publication records of that same work, not independent evidence.

Levels: A = peer-reviewed; B = preprint, public benchmark, or independent research; C = official/vendor account; D = community/press. A vendor-authored preprint remains B and is explicitly flagged. An A label does not imply independence from industry.

`read = yes` means the primary source itself was opened and its relevant text read, including the methods/results or technical sections used here. It does not mean every appendix or linked reference was read. Search snippets and third-party summaries alone never qualify. Dates are verified publication/version dates unless explicitly labeled as access dates; an unknown publication day is not invented.

| key | title and URL | date | type | level | read |
| --- | --- | --- | --- | --- | --- |
| metr-rct | [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, v1](https://arxiv.org/html/2507.09089v1) | 2025-07-12 | Independent randomized field-study preprint; METR | B | yes |
| metr-update | [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/) | 2026-02-24 | Independent research update; METR; preliminary follow-up | B | yes |
| teammate | [The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork](https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702) | 2026-06-12 | Peer-reviewed field experiment, Organization Science; corporate partner P&G | A | yes |
| longmemeval | [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf) | 2026-11-13 (accessed; exact publication day not established) | Peer-reviewed ICLR paper; university/Tencent authors, vendor affiliation | A | yes |
| realmem | [RealMem: Benchmarking LLMs in Real-World Memory-Driven Interaction, v1](https://arxiv.org/html/2601.06966v1) | 2026-01-11 | Benchmark preprint; synthesized project dialogues | B | yes |
| memoryarena | [Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks, v2](https://arxiv.org/html/2602.16313v2); [ICML publication record](https://proceedings.mlr.press/v306/he26am.html) | 2026-09-17 (v2) | Public benchmark/revised preprint; conference publication verified, later v2 conservatively classified B | B | yes |
| zep | [Zep: A Temporal Knowledge Graph Architecture for Agent Memory, v1](https://arxiv.org/html/2501.13956v1) | 2025-01-20 | Vendor-authored architecture and benchmark preprint; Zep AI | B | yes |
| harness-2025 | [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 2025-11-26 | Vendor engineering account; Anthropic | C | yes |
| harness-2026 | [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) | 2026-03-24 | Vendor engineering account; Anthropic | C | yes |
| context-files | [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?, v3](https://arxiv.org/html/2602.11988v3) | 2026-09-29 | Empirical preprint; ETH Zurich/LogicStar.ai, vendor affiliation; later version used | B | yes |
| compaction | [Benchmarking Long-Horizon Agent Context Compaction with CompactionBench](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf) | 2026-11-13 (accessed; exact publication day not established) | Vendor-affiliated preprint; Microsoft/UIUC; PDF under dated upload directory | B | yes |
| mast | [Why Do Multi-Agent LLM Systems Fail?](https://papers.nips.cc/paper_files/paper/2025/file/b1041e52d3be19f0a9bc491657488e4a-Paper-Datasets_and_Benchmarks_Track.pdf); [publication record](https://papers.nips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html) | 2026-11-13 (accessed; exact publication day not established) | Peer-reviewed NeurIPS Datasets and Benchmarks paper | A | yes |
| scaling | [Towards a Science of Scaling Agent Systems, v3](https://arxiv.org/html/2512.08296v3); [version history](https://arxiv.org/abs/2512.08296) | 2026-04-08 | Controlled benchmark preprint; Google/university authors, vendor affiliation | B | yes |
| scaffolding | [Scaffolding Human–AI Collaboration: A Field Experiment on Behavioral Protocols and Cognitive Reframing, v1](https://arxiv.org/html/2604.08678v1) | 2026-04-09 | Vendor-authored field-study preprint; Microsoft, retailer participants | B | yes |
| statebench | [Introducing STATE-Bench: A benchmark for AI agent memory](https://opensource.microsoft.com/blog/2026/05/19/introducing-state-bench-a-benchmark-for-ai-agent-memory/) | 2026-05-19 | Vendor benchmark announcement and method description; Microsoft; code not audited | C | yes |
| arebench | [ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces, v1](https://arxiv.org/html/2611.14364v1) | 2026-11-10 | Research-workspace benchmark preprint; newly released, no replication established here | B | yes |

## Reading audit

- `metr-rct`: abstract, study design, time accounting, results summary, and caveats; `metr-update`: results, selection effects, concurrency measurement, and proposed redesign.
- `teammate`: published article, experimental design, performance results, and sample footnotes. The published text distinguishes 791 workshop completers and 776 complete survey records; this review avoids mixing denominators from earlier drafts.
- `longmemeval`: PDF abstract and sections 3–4, including benchmark abilities, evaluation timing, and indexing/retrieval/reading design.
- `realmem`: sections 3–5, especially synthesis, evaluation setup, Tables 2–4, and their interpretation. Rankings in the prose and Table 2 do not consistently align, so no product-ranking claim is used.
- `memoryarena`: v2 benchmark description and sections 4.3–4.6, latency table, conclusions, and scope limits; ICML landing page read. The proceedings PDF fetch failed because of its content type, so the full-text analysis uses the explicitly identified arXiv v2.
- `zep`: sections 2–3, especially source links, two time axes, and contradiction invalidation. Performance claims are not used to rank products.
- `harness-2025`: environment setup, incremental progress, testing, restart routine, and limits; `harness-2026`: architecture, evaluation, and removal of resets/sprints as models changed.
- `context-files`: v3 abstract, benchmark description, behavioral analyses, ablations, limitations, and conclusion. Use the revised conclusion about nonsignificant task-success differences, not the stronger wording in older search snippets.
- `compaction`: PDF abstract, sections 3–5, algorithms, and main evaluation table. Use Table 3 values and their stated comparator rather than combining headline improvements with different baselines.
- `mast`: final proceedings abstract, dataset construction, taxonomy, annotation method, and stated coverage limitations.
- `scaling`: v3 architecture/setup, section 4.2 results, cross-domain validation, and limitations. The older abstract's 180 configurations and fit statistics are not substituted for v3's 260 configurations.
- `scaffolding`: abstract, intervention design, Task A/Task B results, attrition bounds, and grading caveats.
- `statebench`: complete substantive article, especially evaluation loop and metrics. Its no-memory baseline is not a demonstrated benefit from adding memory.
- `arebench`: task construction, acceptance rubric, contextual-requirement comparison, resource analysis, and judge sensitivity. This is project-continuation evidence, not a longitudinal owner-productivity trial.
