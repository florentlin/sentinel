# A6–A7 — Durability of harnesses in the face of model progress & evaluation of "effective work" with AI agents

*Research notes of 2026-09-23. Restricted access during collection: the proxy blocked arxiv.org, metr.org, openai.com, martinfowler.com, cognition.ai, vercel.com, langchain.com, ycombinator.com, among others. The web search budget ran out along the way. Read in full: anthropic.com, Claude docs (platform.claude.com, code.claude.com), Google Cloud blog, cloned public GitHub repos (openai-cookbook, METR/eval-analysis-public, SWE-bench leaderboards, Harbor, HAL, mini-SWE-agent, Agentless, MAST, L. Martin's blog, promptfoo, Langfuse, Inspect) and GitHub issues. The rest comes from search excerpts or secondary sources: to be re-verified before any citation in the paper.*

*Markers. **(read)**: primary source read in session. **(excerpt)**: known only through a search excerpt or an aggregator. **(unverified)**: prior knowledge not re-verified. Source types: [peer-reviewed] [preprint] [benchmark] [official docs] [vendor blog] [community] [internal calculation]. **[vendor figure]**: figure published by a vendor, not audited.*

---

## 1. Does a harness's value depend on model capability? Arguments and data

### Takeaway
A harness's value does not grow with model capability. Two families of components move in opposite directions:
- **Components that compensate for a behavioral weakness lose value with each generation**, until they become harmful. Examples: forced decomposition, context resets, mandatory reviews or checks, instructions such as "be thorough", multi-agent orchestration.
- **Components that provide an environment and a verification signal keep their value.** Examples: generic tools, tests, sandbox, feedback.

Measured orders of magnitude:
- On SWE-bench Verified, a *bash-only* agent of about 100 lines lands within 2–4 pp of the best scaffold, with the same model.
- On Terminal-Bench 2.x, the gaps attributed to the harness range from 4.5 to 13.7 pp.
- Infrastructure noise alone already accounts for 1.5 to 6 pp.

### Cited Findings

**Founding arguments**
- **Sutton, "The Bitter Lesson" (March 13, 2019).** "The biggest lesson that can be read from 70 years of AI research is that general methods that leverage computation are ultimately the most effective, and by a large margin." [essay] (quote read via L. Martin; date unverified) — [Sutton](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)
- **Hyung Won Chung (OpenAI), talk.** "Add structures needed for the given level of compute and data available. Remove them later, because these shortcuts will bottleneck further improvement." Quoted by Lance Martin (LangChain), who adds that we "often fail to remove" all the structure added. [community] (read, secondary source) — [L. Martin, "Learning the Bitter Lesson", July 30, 2025](https://rlancemartin.github.io/2025/07/30/bitter_lesson/); [Chung video](https://youtu.be/orDKvo8h71o)
- **L. Martin's experience report on open-deep-research.**
  - Late 2024: orchestrator-worker workflow without tool calling, judged more reliable at the time.
  - This choice became a bottleneck as tool calling and MCP improved.
  - The move to multi-agent was incomplete: sections were still written in parallel, hence disjointed reports.
  - After removing this structure: 43.5 on Deep Research Bench (top 10).
  - Lessons drawn: "Understand your application structure / Re-evaluate structure as models improve / Make it easy to remove structure".
  - [practitioner blog] (read) — [same source](https://rlancemartin.github.io/2025/07/30/bitter_lesson/)
- **L. Martin, "Agent design patterns" (January 9, 2026).** "Much of the prompting or scaffolding packed into agent harnesses might get absorbed by models." [practitioner blog] (read) — [the post's GitHub source](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md)

**Anthropic's position (which evolves over time)**
- **"Building effective agents" (E. Schluntz, B. Zhang, December 19, 2024).** "consider adding complexity *only* when it demonstrably improves outcomes". Frameworks "often create extra layers of abstraction that can obscure the underlying prompts and responses". On SWE-bench: "we actually spent more time optimizing our tools than the overall prompt". [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **"Raising the bar on SWE-bench Verified" (January 6, 2025).** "give as much control as possible to the language model itself, and keep the scaffolding minimal". Only two tools (bash, edit) give 49% (previous state of the art: 45%). The post also notes that performance "can vary significantly based on this scaffolding, even when using the same underlying AI model". [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet)
- **"Effective context engineering" (September 29, 2025).** "'Do the simplest thing that works' will likely remain our best advice". And: "As model capabilities improve, agentic design will trend towards letting intelligent models act intelligently, with progressively less human curation." [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **"Effective harnesses for long-running agents" (J. Young, November 26, 2025).**
  - Architecture: an initializer agent, then coding agents. State artifacts: JSON feature list (200+ features marked "failing"), `claude-progress.txt`, `init.sh`, git commits.
  - Failures addressed: one-shot attempt that exhausts the context, premature victory declaration, features checked off without end-to-end testing.
  - **No quantitative results.**
  - The post acknowledges: "still unclear whether a single, general-purpose coding agent performs best … or … a multi-agent architecture".
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- **"Harness design for long-running application development" (P. Rajasekaran, March 24, 2026).**
  - Three-role harness: planner, generator, evaluator (the latter via Playwright MCP).
  - With Opus 4.5, "Retro Game Maker": solo in 20 min for $9, full harness in 6 h for $200, i.e. 20× the cost [vendor figure]. No quantitative quality metric in what was read.
  - Moving to Opus 4.6: "I started by removing the sprint construct entirely". The evaluator now makes a single pass, at the end of the run. Since Opus 4.6 "largely removed" *context anxiety*, the context resets are dropped. DAW app: 3 h 50 for $124.70.
  - Stated principle: "Every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing, both because they may be incorrect, and because they can quickly go stale as models improve."
  - Method: radical cuts failed to reproduce the performance. The author switched to "removing one component at a time and reviewing what impact it had".
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps)

**OpenAI's and the Codex team's position**
- **"Harness engineering: leveraging Codex in an agent-first world" (R. Lopopolo, February 11, 2026).** Internal 5-month experiment: about 1M lines, 0 lines written by hand. Humans design the environment. Faced with a failure: "what capability is missing, and how do we make it both legible and enforceable for the agent?" [vendor blog] (excerpt, openai.com blocked) — [OpenAI](https://openai.com/index/harness-engineering/); [wiki page](https://businessdatasolutions.github.io/ai-wiki/sources/2026-02-11-lopopolo-codex-harness-engineering)
- **Codex Prompting Guide (cookbook, targeting `gpt-5.3-codex`).**
  - Start from the standard Codex-Max prompt and "make tactical additions".
  - For a prompt optimized for GPT-5 or a third-party model, "we recommend making more significant changes".
  - "remove all prompting for the model to communicate an upfront plan, preambles, or other status updates during the rollout, as this can cause the model to stop abruptly".
  - Native compaction replaces "ad-hoc scaffolding and conversation summarization".
  - [official docs] (read) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/codex_prompting_guide.ipynb)
- **GPT-5 Prompting Guide (August 2025), Cursor case.**
  - The block "`<maximize_context_understanding>` Be THOROUGH…" worked with older models. With GPT-5, it became "counterproductive": "caused the model to overuse tools by calling search repetitively". Fix: softened language.
  - On contradictory instructions: "poorly-constructed prompts containing contradictory or vague instructions can be more damaging to GPT-5 than to other models, as it expends reasoning tokens searching for a way to reconcile the contradictions".
  - [official docs] (read) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/gpt-5_prompting_guide.ipynb)
- **GPT-5.2 Prompting Guide.** The model has "More deliberate scaffolding: Builds clearer plans and intermediate structure by default". It therefore does part of what planning scaffolds used to do. [official docs] (read) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/gpt-5-2_prompting_guide.ipynb)

**Claude Code team**
- **Boris Cherny.**
  - A copy of "The Bitter Lesson" is posted within the team. Motto: "never bet against the model", and build for the model expected in 6 months.
  - At YC Startup School 2026 (late July 2026, just after the release of Opus 5), he reportedly said he had removed **more than 80% of the Claude Code system prompt**: the model would be "a little bit more intelligent without these prompts".
  - Attributed instruction: "Every 6 months, delete your claude.md file, delete your skills, and delete your hooks".
  - [community, secondary reports] (excerpt; YC video not accessible) — [YC Library](https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code); [BigGo](https://finance.biggo.com/news/7df48019614f68c0); [barath.ai](https://www.barath.ai/learnings/boris-cherny-yc-startup-school-2026); [reporails](https://reporails.com/articles/opus-5-delete-your-claudemd)
- **Toolset size.** Claude Code uses "around a dozen tools" and Manus "fewer than 20 tools" (statements by B. Cherny and P. Ji reported by L. Martin, 2026). [community] (read, secondary source) — [L. Martin 2026](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md)

**Minimalist agents versus complex agents (measurements)**
- **mini-SWE-agent.** "Just some 100 lines of python". Bash only, no tool-calling interface. Independent actions via `subprocess.run`, linear history. "Scores >74% on SWE-bench verified". The team's finding: "as LMs have become more capable, a lot of this is not needed at all". [README] (read) — [GitHub](https://github.com/SWE-agent/mini-swe-agent)
- **Comparison, with the same model, on the official SWE-bench Verified leaderboard data** (`leaderboards.json`, commit of 2026-09-01):

  | Model | mini-SWE-agent | Best complex scaffold | Gap |
  |---|---|---|---|
  | Claude Opus 4.5 | 76.8% (high, $0.75/instance, 2026-02-17) | 79.2% (Sonar Foundation Agent; live-SWE-agent) | 2.4 pp |
  | Gemini 3 Pro | 74.2% | 77.4% (live-SWE-agent) | 3.2 pp |
  | Claude Sonnet 4.5 | 71.4% | 74.8% (Sonar) | 3.4 pp |

  - Other mini-SWE-agent runs: Opus 4.6 at 75.6% ($0.55); MiniMax M2.5 at 75.8% for **$0.07**/instance.
  - Many complex submissions carry `checked=False`: they are not verified by the SWE-bench team.
  - [benchmark + internal calculation] (read) — [SWE-bench leaderboards.json](https://github.com/SWE-bench/swe-bench.github.io/blob/master/data/leaderboards.json)
- **Agentless (UIUC, 2024).** Pipeline without an agent: localization, repair, validation. 27.3% on SWE-bench Lite at $0.34/issue (July 2024), then 40.7% on Lite and 50.8% on Verified with Claude 3.5 Sonnet (December 2024). [preprint + README] (read) — [GitHub](https://github.com/OpenAutoCoder/Agentless); [arXiv 2407.01489](https://arxiv.org/abs/2407.01489)
- **Terminus-2**, reference agent of Harbor and Terminal-Bench. The model receives the terminal output and answers in JSON `{analysis, plan, commands[{keystrokes, duration}]}`. The keystrokes are sent as is, tmux-style, without any specialized tool. [source code] (read) — [Harbor, `terminus-json-plain.txt`](https://github.com/harbor-framework/harbor)
- **Scaffolds used by METR.** METR's frontier measurements rely on generic scaffolds: `metr_agents/react` for Anthropic and Google models, `triframe` for OpenAI. They are not the vendors' CLIs. [data] (read) — [METR/eval-analysis-public, TH1.1 `runs.jsonl`](https://github.com/METR/eval-analysis-public)

**HAL, ablations and scaffold effect**
- **HAL, Holistic Agent Leaderboard (Kapoor et al., Princeton; arXiv 2510.11977; ICLR 2026).**
  - Scale: 21,730 rollouts, 9 models × 9 benchmarks (code, web, science, customer service), about $40k.
  - Higher reasoning effort **reduced** accuracy in 21 of 36 runs.
  - On ScienceAgentBench, o4-mini and GPT-5 both score 30%, but o4-mini costs about 5× less.
  - The most expensive models are rarely the most cost-effective.
  - Claim found only in secondary summaries: a mid-tier model with a better scaffold can beat a poorly tooled frontier model.
  - [peer-reviewed, ICLR 2026] (excerpt, arXiv blocked) — [arXiv](https://arxiv.org/abs/2510.11977); [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0928f924a344aaebbb7f6cd8d56e34c-Paper-Conference.pdf)
- **Current status of HAL.** The harness is archived: "HAL leaderboard results are no longer being updated through this harness. We are focusing our current work on agent reliability" (Reliability Dashboard). [README] (read, commit 2026-07-01) — [princeton-pli/hal-harness](https://github.com/princeton-pli/hal-harness)
- **LangChain, deepagents-cli.** On Terminal-Bench 2.0, the score goes from 52.8 to 66.5 (+13.7 points, from top 30 to top 5) "by only changing the harness". Methods: self-verification loops, loop detection, context injection (directory map, time-budget alerts), "reasoning sandwich". Model and date unverified. [vendor blog] (excerpt) — [LangChain](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)
- **Terminal-Bench 2.1, the notion of "model–harness fit".** Claude Opus 4.6 gets 79.8% with ForgeCode versus 75.3% with Capy. Quote attributed to V. Trivedy (LangChain): "Opus 4.6 in Claude Code scores far below Opus 4.6 in other harnesses". [community] (excerpt) — [N. Bustamante](https://nicolasbustamante.com/blog/model-harness-fit); [Snorkel TB 2.1](https://snorkel.ai/leaderboard/terminal-bench-2-1/)
- **Anthropic, infrastructure noise (G. Segato, February 5, 2026).**
  - On Terminal-Bench 2.0, the gap between the strictest resources and unlimited resources reaches **+6 pp (p < 0.01)**. On SWE-bench, +1.54 pp at 5× the RAM.
  - Recommendation: "leaderboard differences below 3 percentage points deserve skepticism until the eval configuration is documented and matched".
  - "A few-point lead might signal a real capability gap—or it might just be a bigger VM."
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/infrastructure-noise)
- **Google Research, "Towards a Science of Scaling Agent Systems" (Dec. 2025).**
  - 180 configurations: 5 architectures × 3 LLM families.
  - Multi-agent coordination has **diminishing or negative** returns (β = −0.408, p < 0.001) once the single agent exceeds about 45%.
  - Independent agents amplify errors 17.2×, versus 4.4× with centralized coordination. Predictive R² = 0.513.
  - [preprint] (excerpt) — [arXiv 2512.08296](https://arxiv.org/abs/2512.08296); [Google Research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)
- **POSTECH, "The Interplay of Harness Design and Post-Training in LLM Agents" (June 24, 2026).** The harness is treated as a controlled dimension: exposed tools, descriptions, auxiliary information. "Performance improves monotonically with harness informativeness at zero-shot", and this holds after in-distribution post-training. Harness and post-training "cannot be treated as separable". [preprint] (excerpt, abstract only) — [arXiv 2606.25447](https://arxiv.org/abs/2606.25447)
- **Automatic harness optimization (2026).** Self-Harness reports +20 pp on Terminal-Bench 2.0 for open models (MiniMax, Qwen, GLM). Meta-Harness (Stanford IRIS) optimizes the harness end to end. [preprints] (excerpt via a community list, claims unverified) — [Self-Harness 2606.09498](https://arxiv.org/abs/2606.09498); [Meta-Harness 2603.28052](https://arxiv.org/abs/2603.28052); [awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering)

**Contradictions to flag**
- **Does the harness matter a lot or a little?**
  - A lot, according to HAL, LangChain and Bustamante: from 4.5 to 13.7 pp.
  - A little, according to SWE-bench Verified: 2–4 pp between mini-SWE-agent and the best scaffold.
  - And part of these gaps is due to infrastructure noise (1.5 to 6 pp).
  - Possible reconciliations:
    - the type of benchmark (Terminal-Bench is long and environment-rich; SWE-bench Verified is saturated);
    - the nature of the gains (verification and environment context rather than behavior instructions);
    - the harness–model fit.
- **Anthropic advocates simplicity (2024–2025)** but in 2026 publishes a 3-agent harness that costs 20× more. The same post justifies complexity at the frontier of what the model cannot do, then removes it as soon as the next model comes out.
- **POSTECH ("more informative = better") versus "less is more".** Likely distinction: an *informative* harness (tools, observations, feedback) is not a *prescriptive* harness (behavior rules).

### Inferences
- Distinguish two categories:
  - the **environment harness** (generic tools, sandbox, tests, persistent state, feedback), which keeps its value;
  - the **crutch harness** (behavior instructions, forced orchestration, prescribed checks), whose value declines with each generation and can turn negative.
- **Harness gains seem larger for weak or cheap models**: Self-Harness on open models, Google's 45% threshold. A harness could therefore mainly serve to make cheaper models viable. On a frontier model, the marginal gain is small.
- **The vendor's harness is not necessarily the best for its own model** (Trivedy). Moreover, METR measures the frontier with simple generic scaffolds. So evaluate model × harness, never the model alone.
- **Any gap below about 3 pp between harnesses is inconclusive** without a matched infrastructure configuration.

### Gaps
- **No public controlled study** compares heavy community harnesses (OmO, BMAD, SuperClaude, spec-kit) with a bare CLI on the same tasks with 2026 models.
- **OpenAI's harness engineering**: details not read (openai.com blocked) — size of the AGENTS.md "table of contents", number of PRs, team size.
- **HAL figures per scaffold**: not read (arXiv blocked).
- **Statements by Noam Brown** and **interviews with the Codex team** on removing scaffolding with each generation: not found or unverified. For Codex, only the guidance in the prompting guides is documented.
- **Primary source for Claude Code's "−80%"** (YC video): not consulted.

---

## 2. Field reports: harnesses that became counterproductive, and vendor guidance

### Takeaway
Field signals converge, including for the user's GPT-5.6 Sol + OmO case, on an identifiable mechanism:
- Orchestration and verification rules designed for less autonomous models, often **contradictory**, push recent models to **over-plan, over-delegate and over-verify**.
- These models are more literal, more proactive and more conscientious. Result: time and tokens multiplied.
- Anthropic and OpenAI now **explicitly** recommend removing these instructions.

Limitation: most of it is **anecdotal** (n = 1–2 tasks, no control). No controlled "heavy harness versus bare CLI" comparison was found.

### Cited Findings

**The oh-my-opencode / oh-my-openagent (OmO) case**
- **Status.**
  - Project renamed oh-my-openagent; the npm package is still published under both names.
  - In January 2026, Anthropic blocked OAuth for Claude subscriptions in third-party tools, citing OmO; its terms of service were formalized in February 2026 [community/press] (excerpt) — [npm](https://www.npmjs.com/package/oh-my-openagent); [opencode #6930](https://github.com/anomalyco/opencode/issues/6930).
  - As of September 23, 2026, OmO already routes to GPT-6 Astra, Sol and Luna, and to Claude Opus 5.5 [community] (read) — [#8701](https://github.com/code-yeongyu/oh-my-openagent/issues/8701), [#8714](https://github.com/code-yeongyu/oh-my-openagent/issues/8714).
- **#6074, "GPT-5.6 overuses orchestration tools" (July 13, 2026).**
  - GPT-5.6 is routed to the prompt family written for GPT-5.5.
  - The prompt injects "Multi-step task? ALWAYS consult Plan Agent first. Anything else (2+ steps…) -> task(subagent_type="plan") FIRST", which contradicts the direct-execution exemptions.
  - Finding: "GPT-5.6 must choose among contradictory rules… when direct action and an additional tool call are both defensible, it tends to choose the latter".
  - Impacts listed: latency, cost, failure surfaces, reduced adherence to instructions. The repo's tests only check for the presence of strings.
  - [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6074)
- **#6087 (July 13, 2026).** Hephaestus on `gpt-5.6-sol` invokes Metis and does "Prometheus-style" pre-planning. This behavior was not observed with `gpt-5.5` in v4.13.0. [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6087)
- **#6128, non-converging "ulw-plan" review (July 15, 2026).**
  - Task 1: **34 review rounds** (Prometheus → Momus + Oracle), before implementation. The last rounds add speculative requirements. The deadlock only ended when the model was changed.
  - Task 2: with a restricted "review contract" supplied by hand, **3 rounds**.
  - Not observed with DeepSeek V4 or GPT-5.5. Loops of 18 rounds are already mentioned in PR #5908.
  - [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6128)
- **#8190 (September 12, 2026).**
  - OmO's internal review (sisyphus on a top-tier Anthropic model at max reasoning) misses a latent defect.
  - The same review, handed in one shot to a standalone Codex CLI or Claude CLI, finds this defect "plus several more" (over 100 tool calls).
  - Author's diagnosis: "Strongest-tier model, worse result => we suspect the gap is the harness/method".
  - [community, n=1] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/8190)
- **#4600 (May 29, 2026), a user's measurements.** Request of about 181 KB, including a system prompt of about 64 KB resent with every request; the description of the `skill` tool alone is 38,854 characters. [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4600)
- **#4091 (May 16, 2026), prompt slimming in production.** Librarian prompt cut from 6,184 to ~700 tokens (−89%), Sisyphus from 4,638 to ~4,000 (−14%). "No degradation" on standard tasks (GLM-5.1, Sonnet 4, Gemini 2.5 Pro). Verification, however, relies on an LLM audit: weak protocol. [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4091)
- **opencode PR #26821 (merged May 16, 2026).** Slimming of the shell, todowrite and task prompts (todowrite: 1,380 → 337 words). Maintainer's rationale: "models have gotten much smarter and most of these details should have little to no impact on outcomes at this stage". [community/maintainer] (read) — [GitHub](https://github.com/anomalyco/opencode/pull/26821)
- **#4144 (May 18, 2026).** Sisyphus on GPT-5.5 follows hallucinated `system-reminder` blocks as if they were real; the behavior goes away when reverting to an earlier version of OpenCode. Illustrates the harness × model × tool-version coupling. [community] (read) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4144)
- **G. Glukhov's review.** OmO runs reportedly consume "approximately three times the tokens" of bare OpenCode in some scenarios. [community] (excerpt) — [glukhov.org](https://www.glukhov.org/ai-devtools/opencode/oh-my-opencode-experience/)
- **GPT-5.6 background.**
  - Released July 9, 2026 in Luna, Terra and Sol variants. For Sol, S. Altman announces "54% more token-efficient" in coding [marketing] (excerpt) — [OpenAI](https://openai.com/index/gpt-5-6/); [Wikipedia](https://en.wikipedia.org/wiki/GPT-5.6).
  - Since then: GPT-6 Astra (September 3, 2026), then GPT-6 Sol and Luna (September 22, 2026) (excerpt) — [TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/); [OpenAI](https://openai.com/index/gpt-6-astra/).
- **The user's case (internal, n=1).** With GPT-5.6 Sol, OmO took about 4 h of reasoning for a result obtained in under 1 h with a single prompt, without a harness. It is an anecdote, but consistent with the mechanisms documented in #6074, #6087 and #6128.

**SuperClaude and BMAD**
- **SuperClaude #299 (August 24, 2025).** A fresh session is already at **64k/200k tokens (32%)** before any input: MCP tools 37.6k, system tools 12.3k, memory files 10.5k. [community] (read) — [GitHub](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/299)
- **SuperClaude, configuration files.** About 70k tokens reported. [community] (excerpt) — [#64](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/64)
- **BMAD #1235 (January 1, 2026).** `create-story` consumes **80–100k tokens per step** (Sonnet via Claude Code), on a PRD of ~1,400 lines and an architecture of ~4,800 lines. Identified cause: "unbounded deep analysis". [community] (read) — [GitHub](https://github.com/bmad-code-org/BMAD-METHOD/issues/1235)
- **BMAD #1188 (December 25, 2025).** The validation workflow requires 3 sessions for a single logical task. Model message quoted by the author: "I just burned 100K tokens and accomplished nothing". [community] (read) — [GitHub](https://github.com/bmad-code-org/BMAD-METHOD/issues/1188)

**Spec-driven development (SDD)**
- **B. Böckeler (Thoughtworks, October 2025), on Kiro, spec-kit and Tessl.**
  - On a small bug fix, Kiro produced 4 user stories and 16 acceptance criteria.
  - Findings: review overload, false sense of control, poor fit for small tasks.
  - She distinguishes three levels: spec-first, spec-anchored, spec-as-source.
  - [practitioner blog] (excerpt, martinfowler.com blocked) — [HN discussion](https://news.ycombinator.com/item?id=45610996); [summary](https://daniliants.com/insights/understanding-spec-driven-development-kiro-spec-kit-and-tessl/)
- **F. Zaninotto (Marmelab), "Spec-Driven Development: The Waterfall Strikes Back" (November 12, 2025).** Risk of a return to big-design-up-front. [practitioner blog] (excerpt) — [Marmelab](https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html)
- **Vendor-side nuance.**
  - Opus 5 "performs best when given the complete task specification up front and left to run" (read).
  - Claude Code: "Plan mode is useful, but also adds overhead… If you could describe the diff in one sentence, skip the plan" (read).
  - [official docs] — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5); [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

**Heavy multi-agent setups**
- **Anthropic, multi-agent research system (June 13, 2025).**
  - +90.2% versus single-agent Opus 4, on an internal research eval [vendor figure].
  - An agent consumes about **4×** the tokens of a chat; a multi-agent system about **15×**. Tokens explain 80% of the variance on BrowseComp.
  - Caveat in the post: "most coding tasks involve fewer truly parallelizable tasks than research".
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **Cognition, "Don't Build Multi-Agents" (W. Yan, 2025).** Insufficient context sharing between subagents. [vendor blog] (referenced by L. Martin, not re-read) — [Cognition](https://cognition.ai/blog/dont-build-multi-agents)
- **MAST, "Why Do Multi-Agent Systems Fail?" (Berkeley).** Taxonomy of multi-agent failures and a dataset of more than 1,000 annotated traces. [preprint] (README read) — [arXiv 2503.13657](https://arxiv.org/abs/2503.13657); [GitHub](https://github.com/multi-agent-systems-failure-taxonomy/MAST)
- **Anthropic guidance on subagents.**
  - Opus 4.6 has "a strong predilection for subagents… where a simpler, direct approach would suffice".
  - For Opus 5, delegation "multiplies cost and time when applied to small tasks". Anthropic recommends deterministic caps: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, `max_budget_usd`.
  - [official docs] (read) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices); [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)

**Vendor guidance: less prompting and scaffolding**
- **Anthropic, general recommendations.**
  - Opus 4.5 and 4.6 "may now overtrigger. The fix is to dial back any aggressive language": "CRITICAL: You MUST use this tool when…" becomes "Use this tool when…".
  - "Remove over-prompting… 'If in doubt, use [tool]' will cause overtriggering."
  - "Prefer general instructions over prescriptive steps… Claude's reasoning frequently exceeds what a human would prescribe."
  - "Where a technique names a specific model, treat it as measured on that model and re-check it against your own evals."
  - [official docs] (read) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Opus 5.**
  - On explicit verification instructions ("use a subagent to verify"…): "remove them: instructions like these cause over-verification… removing them reduces wasted tokens with no loss in quality [vendor figure]. The same applies to legacy harness scaffolding that adds separate verification steps."
  - "If you carried effort defaults over from a prior model, re-run an effort sweep on your own evals."
  - [official docs] (read) — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)
- **Fable 5 and Mythos 5.**
  - "Capability improvements at this level are also a good prompt to re-evaluate which instructions, tools, and guardrails are still needed."
  - "Skills developed for prior models are often too prescriptive… and can degrade output quality."
  - A token countdown displayed by the harness makes the model propose stopping or summarizing: Anthropic advises not to expose it.
  - [official docs] (read) — [Prompting Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- **Opus 5.5.** Default effort lowered to `medium`, and more thinking per turn at equal effort: "Re-run your effort sweep rather than carrying a setting over". Prompt-side vision workarounds "may no longer be needed". [official docs] (read) — [What's new Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5)
- **Vercel, "We removed 80% of our agent's tools" (late 2025).** The internal text-to-SQL agent d0 was reduced to a bash tool on the file system. Success rate: 100% versus 80%. Example query: 141 s, 19 steps, 67,483 tokens. [vendor blog, small internal eval] (excerpt) — [Vercel](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)

**Anecdote or measurement: ranking of the items above**

| Item | Nature of evidence | Control |
|---|---|---|
| User case, OmO #6074, #6087, #6128, #8190 | anecdote (n = 1–2 tasks) | none (sometimes a model change as counter-example) |
| OmO #4600, SuperClaude #299, BMAD #1235 | consumption measurement (tokens, KB) | no outcome measurement |
| Vercel d0, OmO #4091 | internal before/after | protocol not published |
| Anthropic multi-agent, Claude Code prompt slimming | vendor's internal eval | not reproducible |
| SWE-bench mini, HAL, Google scaling, infrastructure noise | public measurement | reproducible, but on a benchmark |

**Contradictions**
- **Verification by subagents: opposite instructions depending on the model.**
  - For Fable 5: "Separate, fresh-context verifier subagents tend to outperform self-critique".
  - For Opus 5: "do not use subagents to verify or double-check your own work".
  - The guidance is **model-specific** and therefore itself perishable.
- **Multi-agent: opposite results.** Anthropic measures +90% in research; Google finds negative returns beyond 45%, and Cognition advises against. The discriminating criterion is the real parallelizability of the task. Anthropic itself concedes that code is not very parallelizable.

### Inferences
- **The user's 4 h / 1 h case is explained by a documented mechanism**:
  - mandatory, contradictory rules (planning from 2 steps, delegation with "no exceptions");
  - review loops with no cap;
  - tendencies specific to GPT-5.6 (conservatism, tool preference).
  - OpenAI's GPT-5 guide predicts it: contradictions consume reasoning tokens.
- **"Harness drift".** Community harnesses calibrated for model N−1 degrade on model N. OmO routes GPT-5.6 to the prompts written for GPT-5.5. Maintainers must maintain prompt families per model: a recurring upkeep cost.
- **Warning indicators to instrument:**
  - number of planning or review rounds;
  - number of subagents launched per task;
  - share of tokens consumed by the system prompt and tool definitions;
  - time to first code change;
  - ratio of tokens to useful diff.

### Gaps
- **No controlled comparison of OmO, BMAD or spec-kit against a bare CLI** (quality, time, cost) on identical tasks with 2026 models.
- **OmO fix** (PR #6856) and maintainer comments not read.
- **Quality results for BMAD and SDD**: no data found; we only have costs.
- **Vercel primary source** not read: number of queries evaluated unknown.

---

## 3. "Model-proof" design principles: who defends what, with what evidence

### Takeaway
Practitioners and vendors converge on a few principles:
- **Thin harness**, built on generic primitives: bash, files, git, CLI.
- **Each component = a dated hypothesis** about a model weakness. It must be removable and ablated one at a time at each model change.
- **Separate durable project knowledge from perishable behavior instructions.** Durable: what cannot be derived from the code, tests, conventions. Perishable: nudges, orchestration, verification imposed by instruction.
- **Control through executable verification and deterministic guardrails** (tests, hooks, caps, budgets, effort level) rather than emphatic instructions.

On the evidence side, it is mostly expert opinion: the only published ablations are vendor case studies, and no longitudinal study exists.

### Cited Findings
- **"Hypothesis to stress-test" principle and ablation method (Anthropic, March 24, 2026).** Components removed one at a time; massive cuts failed. [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- **Chung and L. Martin: add then remove structure.**
  - What makes structure removable: "Make it easy to remove structure". Framework abstractions make this removal costly (in agreement with W. Yan and H. Chase).
  - L. Martin keeps LangGraph but uses only its low-level building blocks.
  - [practitioner blog] (read) — [L. Martin](https://rlancemartin.github.io/2025/07/30/bitter_lesson/); [H. Chase](https://blog.langchain.com/how-to-think-about-agent-frameworks/)
- **Simplicity, transparency, ACI** (agent-computer interface): "spent more time optimizing our tools than the overall prompt". [vendor blog] (read) — [Anthropic 2024](https://www.anthropic.com/engineering/building-effective-agents)
- **Context engineering (Anthropic, September 29, 2025).**
  - System prompt at the "right altitude": neither hard-coded "brittle logic" nor a vague instruction.
  - "minimal viable set of tools".
  - Just-in-time retrieval, structured notes, compaction.
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Separate the durable from the perishable (Claude Code docs).**
  - CLAUDE.md: "For each line, ask: 'Would removing this cause Claude to make mistakes?' If not, cut it. Bloated CLAUDE.md files cause Claude to ignore your actual instructions!"
  - To include: non-guessable commands, style rules that deviate from defaults, tests, repo etiquette, architecture decisions, environment quirks, pitfalls.
  - To exclude: what can be derived from the code, standard conventions, detailed API documentation, information that changes often, tutorials, file-by-file descriptions.
  - "Treat CLAUDE.md like code… prune it regularly, and test changes by observing whether Claude's behavior actually shifts."
  - Hooks are "deterministic", CLAUDE.md instructions only "advisory". Skills load on demand.
  - "Give Claude a check it can run."
  - [official docs] (read) — [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- **Re-evaluate per model.** "treat it as measured on that model and re-check it against your own evals"; redo an effort sweep for each model (Opus 5, Opus 5.5). [official docs] (read) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Deterministic guardrails rather than prose.** Subagent caps via environment variables, `max_budget_usd`, task budgets, `effort` parameter as "primary control". [official docs] (read) — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5); [Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5)
- **State lives in the environment, not in the prompt.**
  - For long-running agents, Anthropic uses a JSON feature list ("less likely to… overwrite JSON files compared to Markdown"), a progress file and git [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents).
  - "Claude's latest models are extremely effective at discovering state from the local filesystem", hence the suggestion to start from a fresh context rather than compact [official docs] (read) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
- **Memory hygiene (Fable 5).** "Store one lesson per file… Don't save what the repo or chat history already records… delete notes that turn out to be wrong." [official docs] (read) — [Prompting Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- **Make capabilities "legible and enforceable" (OpenAI).** Environment designed for the agent, mechanical enforcement of rules. [vendor blog] (excerpt) — [OpenAI](https://openai.com/index/harness-engineering/)
- **AGENTS.md mechanics in Codex.** Files merged from the root down to the current directory, with a size cap, and injected as `user`-role messages: this is the channel for project knowledge. [official docs] (read) — [Codex prompting guide](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/codex_prompting_guide.ipynb)
- **Few tools, actions pushed to the computer.**
  - Manus: a few atomic tools (bash), CLIs discovered via `--help`, context offloaded to the file system; the "cache hit rate" is the #1 metric there.
  - Vercel moved to a single bash tool.
  - [community/vendor] (read via L. Martin; Vercel as excerpt) — [L. Martin 2026](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md); [Vercel](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)
- **Harness as a portable, optimizable artifact.**
  - Natural-Language Agent Harnesses: control logic externalized in natural language, executed by a shared runtime.
  - Meta-Harness and auto-harness: automatic re-optimization, with a non-regression check.
  - [preprints/community] (excerpt via community list) — [NLAH 2603.25723](https://arxiv.org/abs/2603.25723); [Meta-Harness 2603.28052](https://arxiv.org/abs/2603.28052)

**Contradictions**
- **"Thin harness" versus POSTECH** (more information, more performance) **and LangChain's gains.** Likely reconciliation: thin in *prescription*, rich in *environment information and feedback*. OmO #4091 even claims that tool documentation is redundant with the schemas (anecdotal), which partly contradicts POSTECH.
- **"Delete every 6 months"** (Cherny, secondary) versus the failure of massive cuts at Anthropic (2026). Removal must be **measured**, not dogmatic.

### Inferences
Proposed durability grid, to be tested in the POC:

| Durability | Components |
|---|---|
| **Durable** | non-derivable project knowledge (commands, conventions, architecture decisions, client pitfalls); executable verification (tests, CI, linters, visual diff, preview deployments); environment (sandbox, CLI, permissions); state persistence (git, progress files); observability |
| **Semi-durable** | specs for large features; subagent roles for genuinely parallel work; decomposition templates |
| **Perishable** | behavior nudges ("be thorough", "MUST use X"); imposed planning or review; context resets and countdowns; verification imposed by instruction; personas; model-specific workarounds |

- **Keep a "hypothesis register" per component**: hypothesis, date, model, ablation result, re-evaluation date.

### Gaps
- **No longitudinal study on the lifespan of harness components.**
- **Empirical studies on AGENTS.md and CLAUDE.md** (usefulness, cost) unverifiable in session (arXiv blocked, search budget exhausted). Early-2026 work, notably from ETH Zurich, would be relevant: to be collected.
- **No evidence specific to non-code project work** (briefs, content, UX).

---

## 4. Capability trends and implications for how much structure to build

### Takeaway
Progression of the METR 50% horizon (p50):
- about 1 h in early 2025 (Claude 3.7 Sonnet);
- 12 to 15 h in February 2026 (Opus 4.6);
- 11 to 17 h in mid-2026 (GPT-5.6 Sol, Mythos Preview; figures from secondary sources).

The recent doubling time is estimated at 3–4 months, versus about 7 months over 2019–2025.

Limits of these figures:
- huge confidence intervals;
- task suite unreliable beyond about 16 h;
- **80% horizon (p80) around 1 h** for the early-2026 frontier, according to our approximation;
- mostly software tasks.

SWE-bench Verified is saturated and contaminated: OpenAI stopped reporting its scores on it in February 2026. SWE-bench Pro and Terminal-Bench 2.x take over.

Consequences:
- Structure that compensates for a short horizon loses value within 1 to 2 generations.
- Reliability (p80+, pass^k) remains the limiting factor: invest in verification rather than in steering.

### Cited Findings
- **METR, "Measuring AI Ability to Complete Long Tasks" (March 2025).** The horizon doubles "approximately every 7 months". [preprint] (METR repo README read) — [arXiv 2503.14499](https://arxiv.org/abs/2503.14499); [METR/eval-analysis-public](https://github.com/METR/eval-analysis-public)
- **METR, Time Horizon 1.1 (January 29, 2026).** New, longer tasks; defective tasks removed. A community analysis derives the following doubling times from it, to be confirmed against the METR source:
  - 188 days over the whole period;
  - 129 days since 2023;
  - 89 days since 2024 (about ×10 per year).
  - [METR blog / community] (excerpt) — [METR TH1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1/); [LessWrong](https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year); [limitations (METR, January 22, 2026)](https://metr.org/notes/2026-01-22-time-horizon-limitations/)
- **Recent measurements, all from secondary sources:**
  - Opus 4.6: p50 of about **14.5 h (95% CI: 6 h – 98 h)** (February 2026).
  - Claude Mythos Preview: about **17.4 h** (May 2026).
  - GPT-5.6 Sol: about **11.3 h** (June 2026, pre-deployment evaluation).
  - METR reportedly warns that the task suite is unreliable beyond about 16 h, and that the estimates are sensitive to *cheating*.
  - [community] (excerpt) — [X](https://x.com/AILeaksAndNews/status/2024928974795583855); [LessWrong](https://www.lesswrong.com/posts/WacuyurbABwNv8ziq/estimating-metr-time-horizons-for-claude-opus-4-6-and-gpt-5); [FutureSearch](https://futuresearch.ai/app/p/a/frontier-metr-time-horizon-2029); [METR](https://metr.org/time-horizons/)
- **Approximate reproduction on the public METR TH1.1 data** (simple weighted logistic regression, **not a METR figure**):

  | Model | p50 | p80 |
  |---|---|---|
  | Claude 3.7 Sonnet | ≈ 1.0 h | ≈ 12 min |
  | GPT-5 | ≈ 3.4 h | ≈ 38 min |
  | Claude Opus 4.5 | ≈ 4.9 h | ≈ 49 min |
  | GPT-5.2 | ≈ 5.9 h | ≈ 66 min |
  | Claude Opus 4.6 | ≈ 12 h | ≈ 70 min |

  Data synced on 2026-03-05; more recent models are not included. [internal calculation] (read) — [METR/eval-analysis-public](https://github.com/METR/eval-analysis-public)
- **SWE-bench Verified.**
  - 49% with Claude 3.5 Sonnet (January 2025) (read) — [Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet).
  - 76.8% with a 100-line agent (February 2026) (read) — [leaderboards.json](https://github.com/SWE-bench/swe-bench.github.io/blob/master/data/leaderboards.json).
  - Anthropic: "frontier models are now nearing saturation at >80%" (read) — [Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
  - Opus 4.6 (75.6%) does worse than Opus 4.5 (76.8%) with the same agent: the gap is within the noise, a sign of saturation [internal calculation].
- **OpenAI, "Why SWE-bench Verified no longer measures frontier coding capabilities" (February 2026).**
  - Audit of a 27.6% subset of often-failed problems: **at least 59.4% have defective tests**, which reject correct solutions.
  - GPT-5.2, Claude Opus 4.5 and Gemini 3 Flash reproduce the *gold patches* word for word.
  - OpenAI now recommends the public part of SWE-bench Pro.
  - [vendor blog] (excerpt) — [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/); [X OpenAIDevs](https://x.com/OpenAIDevs/status/2026002219909427270)
- **Terminal-Bench.**
  - v2.0 runs via Harbor ("official harness") [README] (read) — [Harbor](https://github.com/harbor-framework/harbor); [terminal-bench](https://github.com/laude-institute/terminal-bench).
  - v2.1 leaderboards (Snorkel, Artificial Analysis): the top of the ranking is around 75–80%, for example Opus 4.6 + ForgeCode at 79.8% [community/benchmark] (excerpt) — [Artificial Analysis](https://artificialanalysis.ai/evaluations/terminalbench-2-1).
- **Model lineup as of September 23, 2026.**
  - Anthropic: Claude Opus 5.5 ($4/$20 per million tokens), Opus 5, Sonnet 5, Fable 5/5.1, Mythos 5/5.1 (restricted access, Project Glasswing, successor to Mythos Preview) [official docs] (read) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices); [Fable 5 / Mythos 5](https://platform.claude.com/docs/en/models/fable-5/introducing-claude-fable-5-and-claude-mythos-5).
  - Fable 5, according to Anthropic: "particularly effective at end-to-end work that takes a person hours, days, or weeks". Anthropic advises "restructuring harnesses to check on runs asynchronously" [vendor figure/claim] (read).
  - OpenAI: GPT-5.6 (July 9), GPT-6 Astra (September 3), GPT-6 Sol and Luna (September 22) (excerpt).
- **Dependence of structure on capability.** Multi-agent benefits disappear beyond about 45% single-agent success (Google). HAL: maximum reasoning effort often degrades accuracy. [preprints] (excerpt) — [arXiv 2512.08296](https://arxiv.org/abs/2512.08296); [HAL](https://arxiv.org/abs/2510.11977)

### Inferences
- **Observed lifespan of behavior instructions: 1 to 2 generations, i.e. 2 to 6 months.**
  - Anthropic removed sprints and context resets between November 2025 and March 2026.
  - The Claude Code team removed 80% of the system prompt for Opus 5 (secondary source).
  - OmO prompts written for GPT-5.5 broke with GPT-5.6 in about 2 months.
  - In 2026, OpenAI alone shipped three major releases in a row between July and September (GPT-5.6, GPT-6 Astra, GPT-6 Sol/Luna): a quarterly re-evaluation is a minimum.
- **The p80 is 5 to 10 times shorter than the p50.** For client work where reliability comes first, the useful horizon remains about 1 h of human work (early 2026). The decomposition and verification structure therefore keeps a role for long tasks. But it must be **anchored on verification** (acceptance tests) and not on micromanagement of the reasoning.
- **Public benchmarks measure agency work poorly.** An internal task suite is needed (cf. §5).

### Gaps
- **Official METR pages not read** (metr.org blocked): exact TH1.1 figures, measurements for Opus 5.x, Fable, GPT-6.
- **Current SWE-bench Pro scores** (Scale AI) not collected.
- **Changes in Terminal-Bench 2.1 compared with 2.0** unknown.
- **Generalization of horizons beyond software** (METR, "domains", 2025) not verified.

---

## 5. Evaluating "effective work": metrics, benchmarks, frameworks, studies, pitfalls, protocol

### Takeaway
Effectiveness is **multi-objective**: success (pass@1, pass^k), quality (defects, rework), cost (tokens, cost per successful task), wall-clock time and **human attention** (interventions, minutes of supervision).

Public benchmarks are contaminated, saturated and noisy (±3–6 pp). In field studies, perception and measurement diverge:
- METR 2025: **19% slower** while developers believed they were 20% faster.
- METR 2026: protocol abandoned because of selection biases.
- DORA 2025: throughput up, but instability up too.

For a small team, a credible protocol rests on:
- 20 to 50 tasks drawn from real tickets;
- several paired trials per condition;
- mostly deterministic graders;
- an LLM-judge calibrated against humans;
- confidence intervals;
- a re-run for each new model.

### Cited Findings

**Guides and methodology**
- **Anthropic, "Demystifying evals for AI agents" (M. Grace, J. Hadfield, R. Olivares, J. De Jonghe; January 9, 2026).**
  - Vocabulary: task, trial, grader, transcript, outcome, evaluation harness, agent harness.
  - Code-based graders: "Fast, Cheap, Objective, Reproducible" but "Brittle". Model-based: flexible, non-deterministic, "Requires calibration". Humans: the reference, but slow and expensive.
  - pass@k versus pass^k: "By k=10, pass@k approaches 100% while pass^k falls to 0%".
  - Getting started: "20-50 simple tasks drawn from real failures is a great start". Criterion for a good task: "two domain experts would independently reach the same pass/fail verdict". A 0% at pass@100 generally signals a broken task.
  - Distinguish capability evals (low success rate at the start) from regression evals (close to 100%).
  - "You won't know if your graders are working well unless you read the transcripts."
  - LLM-judge: calibrate it against humans and give it an "Unknown" option. Isolate each trial in a clean environment.
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **Anthropic, "A statistical approach to model evaluations" (November 19, 2024).**
  - Recommendations: SEM and 95% CI; clustered standard errors ("can be over three times as large as naive standard errors"); variance reduction through resampling; **paired differences**; power analysis.
  - Correlation between frontier models on popular evals ranges from 0.3 to 0.7.
  - [vendor blog] (read) — [Anthropic](https://www.anthropic.com/research/statistical-approach-to-model-evals)
- **Eval of Anthropic's multi-agent system.** Started with about 20 queries of real usage; LLM-judge with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency); human testing for edge cases. [vendor blog] (read) — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **HAL.** Cost-controlled evaluation, Pareto frontiers between accuracy and cost, automated analysis of agent logs. [peer-reviewed] (excerpt) — [arXiv 2510.11977](https://arxiv.org/abs/2510.11977)

**Useful benchmarks, and their limits**
- **SWE-bench Verified**: retired by OpenAI (contamination, defective tests). The leaderboard publishes the per-instance cost of mini-SWE-agent runs ($0.07 to $0.75), which makes it possible to compute a cost per success (read). **SWE-bench Pro** recommended by OpenAI (excerpt).
- **Terminal-Bench 2.0/2.1** via Harbor (read/excerpt).
- **METR**: time horizons (excerpt).
- **HAL benchmarks beyond code**: USACO, AppWorld, CORE-bench, tau-bench (customer service) (README read) — [hal-harness](https://github.com/princeton-pli/hal-harness).

**Evaluation frameworks (status verified as of September 23, 2026)**
- **Inspect** (UK AI Security Institute): more than 200 ready-to-use evals. (README read) — [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)
- **Harbor** (creators of Terminal-Bench): "Evaluate arbitrary agents like Claude Code, OpenHands, Codex CLI". Parallel execution in sandboxes (Daytona, Modal…), rollouts for RL. (README read) — [harbor-framework/harbor](https://github.com/harbor-framework/harbor)
- **promptfoo**: "now part of OpenAI", remains open source under the MIT license. (README read) — [promptfoo](https://github.com/promptfoo/promptfoo)
- **Langfuse**: "since January 2026 we're part of ClickHouse", MIT outside the `ee` folders. (README read) — [langfuse](https://github.com/langfuse/langfuse)
- **HAL harness**: archived in July 2026. (read)
- **Braintrust, LangSmith, Arize Phoenix**: cited by Anthropic. "Many teams combine multiple tools, roll their own…" (read; Braintrust status unverified) — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Real-world productivity studies**
- **METR, RCT (July 10, 2025).** Experienced open source developers: **19% slower** with AI, while they estimated themselves **20% faster** (excerpt). Size: 16 developers, 246 tasks (unverified). [preprint] — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- **METR, "We are Changing our Developer Productivity Experiment Design" (February 24, 2026).**
  - Cohort started in August 2025: 10 returning participants and 47 new ones, i.e. 57 developers and more than 800 tasks.
  - Raw result: **−4% (CI −15% to +9%)**. The sign convention is ambiguous in the excerpt.
  - Selection bias: 30 to 50% of developers did not submit some tasks that they refused to do without AI; pay went from $150 to $50/h; time measurement unreliable when several agents run in parallel.
  - METR thinks developers are "likely more sped up" in early 2026, but that its data are only "very weak evidence" of it.
  - [METR blog] (excerpt) — [METR](https://metr.org/blog/2026-02-24-uplift-update/); [PDF](https://modern-genai-se.github.io/f2026/assets/paperPDFs/becker-metr-design-update.pdf)
- **DORA 2025 (N. Harvey, D. DeBellis; September 23, 2025).**
  - About 5,000 respondents and more than 100 h of qualitative data.
  - 90% use AI; more than 80% think it has increased their productivity; **30% have little or no trust** in generated code.
  - Key phrase: "AI doesn't fix a team; it amplifies what's already there".
  - AI adoption is now linked to higher delivery throughput, but still to **more instability** (excerpt).
  - The report proposes an AI Capabilities Model with 7 capabilities (list not retrieved).
  - [survey report] (partly read) — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report); [PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
- **Anthropic, internal usage (December 2, 2025).**
  - Method: 132 people surveyed, 53 interviews, 200,000 Claude Code transcripts.
  - Claude is used in 59% of work (28% a year earlier), for a **self-reported** productivity gain of +50% (20% a year earlier).
  - 27% of the assisted work would not have been done otherwise.
  - Increased autonomy: consecutive tool calls from 9.8 to 21.2 (+116%), human turns from 6.2 to 4.1 (−33%).
  - Only 0 to 20% of work is "fully delegable".
  - Biases acknowledged by the authors: social desirability, recall, selection.
  - [vendor research, self-reported] (read) — [Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic)

**Pitfalls**
- **Contamination and defective tests**: SWE-bench Verified (OpenAI, excerpt).
- **Infrastructure noise**: ±1.5 to 6 pp (Anthropic, read).
- **Non-determinism**: require pass^k and multiple trials (Anthropic, read).
- **Underestimated standard errors** without clustering (×3) (read).
- **More effort is not always better**: maximum effort often degrades accuracy (HAL, excerpt).
- **Selection bias and perception versus measurement** (METR 2025/2026, DORA, Anthropic internal).
- **LLM-judge biases**: position, verbosity, self-preference (Zheng et al. 2023, [arXiv 2306.05685](https://arxiv.org/abs/2306.05685); Panickssery et al. 2024, [arXiv 2404.13076](https://arxiv.org/abs/2404.13076); unverified).
- **Graders that over-report**: "A reviewer prompted to find gaps will usually report some, even when the work is sound… Chasing every finding leads to over-engineering" [official docs] (read) — [Claude Code](https://code.claude.com/docs/en/best-practices).
- **Graders that are too literal**: Opus 5 applies "only report high-severity issues" to the letter, hence the recommendation to surface everything and then filter in a separate pass (read).
- **Cheating and shortcuts**: sensitivity of METR horizons to cheating (excerpt); reading the transcripts is mandatory (Anthropic, read).

### Inferences
Internal protocol proposed for a small team (synthesis of the above):

1. **Task suite.**
   - 20 to 50 tasks drawn from past client tickets: bug fix, front-end or back-end feature, integration, migration, content.
   - Each with an executable acceptance criterion (tests, visual diff, checklist validated by two experts).
   - Part of it kept private and refreshed (anti-contamination).
2. **Paired conditions, at constant model and effort.**
   - (A) Bare CLI (Claude Code or Codex) with a minimal AGENTS.md.
   - (B) Same configuration + durable project knowledge.
   - (C) Heavy harness (OmO, BMAD, spec-kit…).
   - Then cross with 2 to 3 models.
   - Ablation of one component at a time for the selected harness.
3. **Trials.** k ≥ 3 to 5 per task and per condition. Report mean pass@1 **and** pass^k, with paired differences, standard errors clustered by task, 95% CI and power analysis. Treat any gap below about 3 pp as noise.
4. **Metrics.**
   - Success.
   - Tokens (input and output, share of the system prompt and tools), cost in $ and cost per success.
   - Wall-clock time and time to first change.
   - Number of human interventions (re-prompts, corrections, approvals) and minutes of attention.
   - Rework: lines modified in review, reopenings within 14 days.
   - Defects: static analysis warnings, post-merge failures.
   - Blind quality score on a rubric.
5. **Grading.** Code-based graders first. LLM-judge with a rubric calibrated against 20 to 30 human ratings, with an "Unknown" option. Human check of 10 to 20%. Reading of transcripts.
6. **Infrastructure.** Isolated containers with fixed resources (Harbor or Inspect), traces retained (Langfuse, Braintrust or Phoenix).
7. **Cadence.** Full re-run for each new model or major tool version (regression suite), plus a hypothesis register per component (cf. §3).
8. **Field validation.** Randomize real tickets across conditions, as METR does, keeping selection biases in mind. Track throughput **and** instability over time (DORA).

### Gaps
- **2026 productivity studies** beyond METR and Anthropic: not collected (budget exhausted). Titles spotted but not read: METR "We spent 2 hours working in the future" (March 19, 2026); AI Futures "Q2.5 2026 Timelines Update: Uplift and Revenue".
- **DORA 2026** unverified.
- **Benchmarks for non-code project work** (briefs, specs, UX, content): none identified. Internal rubrics will be needed.
- **Formalized "cost-of-pass" metric** (Erol et al., 2025) unverified.
- **Names of the 7 DORA capabilities** not retrieved.

---

## Implications for the POC / open questions

- **H1.** With the September 2026 models (GPT-5.6/6, Claude Opus 5.x, Fable), a bare CLI paired with durable project knowledge equals or beats a heavy orchestration harness on typical agency tasks, for less time and fewer tokens.
  - First pilot case: reproduce the "GPT-5.6 Sol + OmO, 4 h" case against "single prompt, under 1 h", with k ≥ 3.
  - Instrument the Plan/Metis/Momus rounds and the number of subagents launched.
- **H2.** The residual value of a harness is concentrated in **verification and the environment** (acceptance tests, preview deployments, visual diff, CLI), not in behavior instructions. To be tested by ablation, component by component.
- **H3.** Behavior instructions have a half-life of about one model generation. To be tested by re-running the suite at each model release, with a hypothesis register.
- **H4.** A harness can remain worthwhile as a **cost lever**: a cheap model with a harness versus a bare frontier model (cf. MiniMax M2.5 at $0.07/instance, Self-Harness). To be measured as cost per success.
- **Open questions.**
  - How to reliably measure the cost in human attention?
  - How to evaluate non-code deliverables?
  - Behaviors vary by model family (GPT-5.6 conservative and tool-oriented, Opus 5 which over-verifies): are per-model configurations needed, or a common minimal configuration?
  - What re-evaluation frequency is sustainable?
  - Client constraints: 30-day retention and no zero data retention on Fable and Mythos, which matters when choosing models for client projects.
