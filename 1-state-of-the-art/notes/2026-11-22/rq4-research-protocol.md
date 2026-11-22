# RQ4 source note on Anthropic's multi-agent research evaluation

Read on 2026-11-22 UTC. The searches below found later controlled comparisons on public research tasks. None identified a public rerun of the June 2025 internal evaluation on the same items and grading rule.

## What can be recovered from the original report

| Question | Evidence from 2025-06-13 |
|---|---|
| What did 90.2% measure? | Anthropic reports that an Opus 4 lead with Sonnet 4 subagents outperformed solo Opus 4 by 90.2% on its internal research evaluation. The article withholds the two scores and their calculation. The percentage cannot be converted to accuracy points, pass rate or a paired interval. It illustrates breadth-first search with a request for the board members of S&P 500 IT companies. [Benefits of a multi-agent system](https://www.anthropic.com/research/multi-agent-research-system) |
| How were outputs graded? | Development started with about 20 representative queries. A model graded hundreds of outputs for factual and citation accuracy, coverage, source quality and efficient tool use. One call returned scores from 0 to 1 and a pass/fail grade. Human testers also examined failures. The article does not tie either count or any particular score to the headline. [Effective evaluation of agents](https://www.anthropic.com/research/multi-agent-research-system) |
| What can be rebuilt? | The lead stores a plan, delegates parallel searches, reviews worker summaries and can commission more work. A separate agent adds citations. The same-day Cookbook commit publishes three example prompts, for the lead, worker and citation roles. The private queries and reference answers, grader prompt and aggregation, baseline harness settings, per-item runs, repeats and arm budgets are missing from these releases. [Architecture overview](https://www.anthropic.com/research/multi-agent-research-system), [three files in the pinned Cookbook commit](https://github.com/anthropics/claude-cookbooks/commit/b6034e05ee90dbafe8c854e44cb6f0381bf57a5e) |
| What were the costs and times? | Typical tokens were about 4× chat for an agent and 15× chat for a team. Parallelizing both agents and tool calls cut time by up to 90% on complex queries. A separate BrowseComp analysis attributed 80% of performance variance to token usage. None supplies the actual tokens, dollars or elapsed time for the two headline arms. [Benefits and parallel tool calling](https://www.anthropic.com/research/multi-agent-research-system) |

Registry key `anthropic-2025-multiagent`, vendor engineering report C. Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox and Daniel Ford describe their own product.

## Later evidence

- **Vendor guidance, 2026-01-23.** Cara Phillips and four named Anthropic contributors report typical token usage of 3–10× a single agent on equivalent tasks. The post gives no per-task observations or rerun of the June comparison. Its named contributors differ from the June byline. `anthropic-2026-multiagent`, C. [Guidance and acknowledgements](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Independent of Anthropic, 2026-07-24.** Kim et al. compared five architectures across six benchmarks and 260 configurations in their own harness. Authors include Google Research and DeepMind staff, whose Gemini models were among those tested alongside GPT-5-family and Claude Sonnet models. With common tool access and matched system-level compute ceilings, 100 BrowseComp-Plus questions yielded mean accuracy of 31.8% solo and 34.7% with decentralized coordination (+2.9 percentage points, +9.2% relative as reported). Centralized coordination gained only 0.2% relative. The released config names the search, document retrieval and completion tools and the Gemini 2.0 Flash grader. This is a fixed-corpus, short-answer test, with a public harness and sampled tasks. `kim-2025-scaling`, peer-reviewed A. [Published article, Fig. 2 and Methods](https://doi.org/10.1038/s42256-026-01268-y), [authors' v3](https://arxiv.org/html/2512.08296v3#S4.SS2), [v2.1.3 configuration](https://github.com/ybkim95/agent-scaling/blob/v2.1.3/run_conf/dataset/browsecomp-plus.yaml)
- **Same vendor, 2026-07-24.** On open-web BrowseComp a prerelease Opus 5 ten-agent team reached 93.6%, 3.1 percentage points above its best single-agent configuration. Ten peers with a 1M-token cap each ran 5.9× faster in derived latency than the 10M-token solo baseline. Cost rose with team size. Cost assumes perfect cache hits, and latency combines reference model speeds with measured tool times. The effort setting was unreleased. The team used identical models and peer messaging, and the evaluation scored answers to different questions from the June evaluation. `anthropic-2026-opus5-card`, vendor system card C. [Card, §§8.11.1–4, pp. 167–172](https://assets.claude.com/ceaf5c7ff2783855203fde8208ec311252dced5b.pdf#page=167)
- **Same vendor, 2026-11-09.** Anthropic compared solo Fable 5.2, a fixed team of five, and an asynchronous team on DRACO's 100 web research and report-writing tasks. The fixed team given 15 minutes outscored the solo agent given 60. They used the same task tools and grader, with a 20M-token ceiling and compaction for the solo arm. Teams spent more tokens within a time budget. The score-versus-token curves were similar. Latency is derived, and an Opus 4.6 grader applied expert-written rubrics. The system cards attribute the later experiments to Anthropic without identifying the six June authors as their investigators. `anthropic-2026-fable52-card`, vendor system card C. [Card, §§8.11.2 and 8.12.2–5, pp. 218–229](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf#page=218)

## Implication for Sentinel

The live-web comparisons support a time-versus-tokens trade on single research tasks. Changing the endpoints from finding a fact to producing a report, or changing centralized delegation to peer coordination, changes the comparison. For a project episode that shares artifacts across sessions, compare the same model, tools, tasks and total token/time ceilings with one agent and with delegation. Keep correctness, actual wall time, aggregate tokens, money and owner review minutes separate. The 90.2% figure supplies neither an expected effect size nor a sample-size assumption for that test.

## Search log

Web searches on 2026-11-22 UTC. The internal-suite and author queries supporting the absence finding were:

- `replicate Anthropic multi-agent research system 90.2% controlled comparison research web agents 2025 2026 single multi agent same budget benchmark GPT Claude`
- `"multi-agent research system" "90.2%" replication Anthropic original evaluation dataset public reproduce -linkedin -facebook -reddit`
- `Jeremy Hadfield Anthropic 90.2% multi-agent research eval follow up paper dataset BrowseComp agent Hadfield Barry Zhang Kenneth Lien 2026 dataset full evaluation`
- `"multi-agent research system" Hadfield new evaluation replication Claude agents research 90.2 report prompt open research LangChain Deep Research Bench same experiment official`
- `"90.2%" "replication" Anthropic research eval dataset "Jeremy Hadfield" research agent evaluation code internal 2026 direct reproduction original Anthropic author report GitHub`
- `"How we built our multi-agent research system" "replication" Anthropic June 2025 internal research eval dataset single-agent Opus released tasks original research evaluation rerun 90.2% GitHub Anthropic Cookbook lead agent 20 queries`
- `"Jeremy Hadfield" "research" multi-agent Anthropic subsequent benchmark Barry Zhang Kenneth Lien Daniel Ford deep research grading dataset 2026 evaluation site:anthropic.com OR site:arxiv.org OR site:github.com/anthropics`
- `"Florian Scholz" "Daniel Ford" Anthropic "multi-agent" benchmark 2026 internal research eval original queries data released Anthropic research agent June 2025 rerun same eval`

Queries for newer models and harnesses included:

- `multi-agent versus single agent web research BrowseComp WideSearch controlled experiment coordination scaling principles agent systems Google DeepMind web browsing cost model 2025 2026`
- `"Claude Opus 5 System Card" "BrowseComp" multi-agent 3.1 10 agents ten research July 2026 Anthropic`
- `Claude Fable 5.2 Opus 5.5 Mythos 5.2 November November 2026 research agents 10 agent harness multi-agent BrowseComp single agent system card site:anthropic.com OR site:assets.claude.com OR site:claude.com`
- `OpenAI GPT-6 GPT-6.1 GPT-6.2 agent harness deep web research multiple agents versus single agent BrowseComp DRACO study same model 2026 November deep research agents topology controlled benchmark`
