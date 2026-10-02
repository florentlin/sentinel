# Ecosystem of coding agents, harnesses, methods and support tools (as of 2026-09-23): catalog and analysis of "generic core + specialization by project type"

Research notes of 2026-09-23 for "sentinel". The scope covers the catalog and comparison of tools. Coordination, portability, token economics (Jev in detail) and evaluation are handled by other researchers.

**Source type legend**:
- `[official docs]`: official repository, documentation, release notes or changelog;
- `[vendor blog]`: vendor communication, self-reported figures;
- `[press]`: media outlet;
- `[community]`: practitioner blog, issue or aggregator;
- `[preprint]`, `[peer-reviewed]`, `[benchmark]`.

**Reading conventions**:
- **[excerpt]**: information read in the excerpt returned by the search engine. The page was not opened, because the network proxy blocked it. The confidence level is therefore reduced.
- **nv**: not verified in this research.
- Stars, licenses and GitHub archive status were recorded on 2026-09-23 via the GitHub search API. The license is the GitHub SPDX field, confirmed by `license:` queries.
- Stars measure popularity, not quality.
- On a GitHub Releases page, dates in the current year are shown without the year. A release "Sep 22" with no year is therefore read as **2026**, which is consistent with the version numbers.

**Research limits**:
- The session's WebSearch budget ran out during the research.
- The proxy blocked, among others: cursor.com, devin.ai, kiro.dev, windsurf.com, developers.openai.com, docs.github.com, github.blog, martinfowler.com, arxiv.org, wikipedia.org, typesafe.ai, theregister.com, finance.yahoo.com, langchain.com and docs.bmad-method.org.
- The primary sources consulted directly are therefore mostly **GitHub repositories** (README, releases, issues, code) and **code.claude.com / claude.com**.
- For closed products (Cursor, Devin, Kiro, Jules, Amp, Factory, Copilot), several facts rely on excerpts.

---

## 1. Coding agents and environments: status in 2026-09, and which ones matter for a multi-platform setup

### Takeaway
The landscape has changed sharply since mid-2026:
- Cursor was acquired by SpaceX (closed on 2026-08-14).
- Since 2026-06-18, Gemini CLI is no longer served to consumer accounts. It is replaced by the proprietary Antigravity CLI.
- Roo Code shut down (archived on 2026-05-15).
- Windsurf became Devin Desktop (2026-06-02).
- The Warp client went open source.
- Anthropic repeatedly blocked the use of Claude subscriptions in third-party harnesses (January 2026).

For a multi-platform setup, three pillars stand out: **Claude Code** (proprietary, richest extension ecosystem), **Codex CLI** (Apache-2.0) and **OpenCode** (MIT, multi-provider). **Copilot CLI** (GA on 2026-02-25) is added for GitHub/Microsoft clients. The other tools are either variants of these bases (Kilo CLI is a fork of OpenCode, Qwen Code a fork of Gemini CLI) or closed products whose trajectory is uncertain.

### Cited Findings

**Table A: coding agents (one row per tool)**

| Tool (vendor) | Category | Principle | License | Platforms / models | Status 2026-09 | Stars | Project relevance (agency) | Sources |
|---|---|---|---|---|---|---|---|---|
| **Claude Code** (Anthropic) | CLI + IDE + Desktop + Web/cloud | Extensible terminal agent: skills, subagents (nested up to 5 levels), hooks, plugins, MCP, LSP, agent teams | Proprietary (Anthropic Commercial Terms) | macOS/Linux/Windows (native binary); Claude models only (Anthropic API, Bedrock, Google Cloud Agent Platform, Microsoft Foundry) | Very active. v2.1.280 (2026-09-22, aggregator; version confirmed by the plugins doc). Models: Sonnet 5 (late June), Opus 5 (July), Fable 5.1 (September). Opus 5.5 as default according to an aggregator, not confirmed in official docs. Auto mode default since 2026-08-14 (Pro/Max/Team) | 147.7k | **High**. Reference for the extension model (plugins, marketplaces, eval). Lock-in to Claude models | [repo](https://github.com/anthropics/claude-code) [official docs]; [What's new](https://code.claude.com/docs/en/whats-new) [official docs]; [Havoptic, 2026-09-22](https://www.havoptic.com/tools/claude-code) [community, excerpt] |
| **Codex** (OpenAI) | CLI (Rust) + IDE extensions + desktop app + cloud | Lightweight agent; origin of AGENTS.md; SDK (`/sdk`) | Apache-2.0 (CLI) | macOS/Linux/Windows; ChatGPT login (Plus/Pro/Business/Edu/Enterprise) or API key. GPT-6 Sol/Luna in the model picker (rust-v0.156.1, 2026-09-23) | Very active. rust-v0.156.0 (2026-09-22): full-screen TUI, `/usage`, worktree sessions. GPT-5.5 retired on 2026-10-14 according to a weak source | 126.1k | **High**. Open-source CLI, OpenAI ecosystem | [repo](https://github.com/openai/codex); [releases](https://github.com/openai/codex/releases) [official docs]; [mean.ceo, 2026-09](https://blog.mean.ceo/codex-news-september-2026/) [community, excerpt, low reliability] |
| **OpenCode** (Anomaly, formerly SST; repository `anomalyco/opencode`) | CLI/TUI + desktop app (beta) | Open-source multi-provider agent; built-in agents `build` / `plan` (read-only) / `general`; plugin ecosystem (OmO) | MIT | Multi-provider (list nv) | Very active. Access through Claude subscriptions broken in January and March 2026 (issues #8544, #10937, #18267) | 209.5k | **High**. Open, multi-model base, underlying Kilo CLI | [repo](https://github.com/anomalyco/opencode) [official docs]; [issue #8544, 2026-01-14](https://github.com/anomalyco/opencode/issues/8544), [#10937, 2026-01-28](https://github.com/anomalyco/opencode/issues/10937), [#18267, 2026-03-19](https://github.com/anomalyco/opencode/issues/18267) [community] |
| **Gemini CLI → Antigravity CLI** (Google) | CLI | Gemini CLI: Apache-2.0, extensions, GEMINI.md, MCP. Antigravity CLI (`agy`): proprietary Go binary, background multi-agent | Gemini CLI: Apache-2.0; `agy`: proprietary (repository = issue tracker) | Gemini CLI remains served to Code Assist Standard/Enterprise licenses and paid API keys | Gemini CLI **stopped being served** to free, AI Pro and AI Ultra accounts on 2026-06-18 (announced at I/O, 2026-05-19 to 2026-05-20). Announcement discussion: 301 negative votes | 107.1k | **Low** for a new setup (instability); **to watch**: `agy` | [Discussion #27274](https://github.com/google-gemini/gemini-cli/discussions/27274) [official docs]; [The Register, 2026-05-20](https://www.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605) [press, excerpt]; [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli) [excerpt] |
| **Cursor** (Anysphere → SpaceX / "SpaceXAI") | IDE + CLI + cloud agents | Agentic IDE | Proprietary | Multi-model. Grok 4.6 announced as a "first-party" model (aggregator, nv) | Acquisition by SpaceX, **$60B in stock**, closed on 2026-08-14. Valuation $29.3B and more than $3B ARR in early 2026 (aggregator) | n/a | **Medium**. Very widespread, but the change of owner makes the model policy and data governance uncertain | [Seeking Alpha](https://seekingalpha.com/news/4633335-spacex-completes-60b-acquisition-of-cursor-as-musk-led-firm-tries-to-gain-edge-in-ai-coding) [press, excerpt]; [SatNews, 2026-08-13](https://satnews.com/2026/08/13/spacex-finalizes-regulatory-procedures-to-close-60-billion-acquisition-of-ai-platform-cursor/) [press, excerpt]; [SEC 10-Q SpaceX](https://www.sec.gov/Archives/edgar/data/0001181412/000162828026052535/spcx-20260630.htm) [official docs, excerpt]; [AI Agents Directory](https://aiagentsdirectory.com/news/ai-agents-news-brief-spacex-acquires-cursor-microsoft-updates-vs-code-and-agentic-ai-expansion) [community, excerpt] |
| **GitHub Copilot** (coding agent + CLI) | CLI + cloud agent + IDE | Autonomous terminal agent: autopilot mode, `/remote` (control from github.com or mobile); delegation from JetBrains | Proprietary (repository `github/copilot-cli` = distribution and issues) | Multi-model (GPT-5 mini and GPT-4.1 included without premium requests) | CLI **GA on 2026-02-25**. JetBrains integration in May–June 2026. Agentic customizations in the usage metrics API (2026-09-17) | 11.2k | **High** for GitHub/Microsoft clients (enterprise governance, metrics) | [GA changelog, 2026-02-25](https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/); [JetBrains, 2026-06-02](https://github.blog/changelog/2026-06-02-introducing-copilot-cli-and-agentic-capabilities-enhancements-in-jetbrains-ides/); [metrics API, 2026-09-17](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) [official docs, excerpt] |
| **Amp** (Amp Inc., spin-off from Sourcegraph in 2025-12) | CLI + VS Code | "Frontier" agent; subagents Oracle (analysis) and Librarian (external libraries); AGENT.md | Proprietary | $20 / $200 subscriptions + credits. Free with the customer's own subscriptions or keys (2026-08) | Active. "40,000 teams in early 2026" (relayed vendor figure, nv) | n/a | **Medium** | [Sourcegraph, Amp page](https://sourcegraph.com/amp) [vendor blog, excerpt]; [A. Dunlop, 2026](https://www.alexdunlop.com/writing/amp-vs-claude-code-worth-switching-2026) [community, excerpt] |
| **Aider** | CLI | Terminal pair programming; repo map, edit formats | Apache-2.0 | Multi-model | **No release since v0.86.0 (2025-08-09)** | 49.1k | **Low** (stagnation). Mostly of historical interest | [releases](https://github.com/Aider-AI/aider/releases) [official docs] |
| **Cline** (Cline Bot Inc.) | VS Code, JetBrains, CLI, desktop, SDK | Plan/Act modes | Apache-2.0 | Anthropic, OpenAI, Gemini, Bedrock, Vertex, Ollama, LM Studio | Active. New in 2026: multi-agent teams, scheduled automations, Slack/Telegram/Discord, headless CI | 69.1k | **Medium-high**. Open, multi-model, in the IDE | [repo](https://github.com/cline/cline) [official docs] |
| **Roo Code** | VS Code | Fork of Cline, "dev team of agents" | Apache-2.0 | — | **Closed**. Announced on 2026-04-21, archived on 2026-05-15. Pivot to Roomote (Slack-centered cloud agent). Community fork: Zoo Code (1.9k stars) | 24.3k (archived) | **None** (to migrate) | [archived repo](https://github.com/RooCodeInc/Roo-Code) [official docs]; [vibecodinghub](https://vibecodinghub.org/blog/roo-code-shutdown), [Bodega One](https://www.bodegaone.ai/blog/roo-code-shutdown-alternatives) [community, excerpt]; [Zoo Code](https://github.com/Zoo-Code-Org/Zoo-Code) |
| **Kilo Code** | VS Code, JetBrains, CLI, cloud, PR review | Code / Plan / Ask / Debug modes. **Kilo CLI = fork of OpenCode** | MIT | "500+ models", billed at the provider's rate with no markup (vendor claim) | Active. Migration guide for Roo users | 27.4k | **Medium** | [repo](https://github.com/Kilo-Org/kilocode) [official docs]; [Kilo, Roo to Kilo migration guide](https://kilo.ai/articles/roo-to-kilo-migration-guide) [vendor blog, excerpt] |
| **Goose** (formerly Block; repository `aaif-goose/goose`) | Desktop + CLI + API | General-purpose agent extensible via MCP (70+ extensions). Reuses existing Claude, ChatGPT or Gemini subscriptions via ACP | Apache-2.0 | 15+ providers; macOS/Linux/Windows | Active. **Neutral governance: Agentic AI Foundation (Linux Foundation)** | 54.6k | **Medium**. Governance neutrality | [repo](https://github.com/aaif-goose/goose) [official docs] |
| **Crush** (Charm) | CLI/TUI (Go) | Multi-model; LSP; MCP (stdio/http/sse); AGENTS.md + CRUSH.md; Agent Skills | **FSL-1.1-MIT** (source-available, becomes MIT after a delay) | macOS, Linux, Windows, Android, *BSD | Active | 28.3k | **Medium-low** (license restrictions) | [repo](https://github.com/charmbracelet/crush) [official docs] |
| **Qwen Code** (Alibaba/Qwen) | CLI + IDE plugins + desktop/web | Fork of Gemini CLI v0.8.2, developed independently since v0.1. Auto-Memory, Auto-Skills, SubAgents, Agent Teams | Apache-2.0 | OpenAI, Anthropic, Gemini and Qwen protocols; Ollama/vLLM | v0.22.0 | 28.1k | **Medium**. Open-weight option | [repo](https://github.com/QwenLM/qwen-code) [official docs] |
| **Factory** (Droids) | CLI + platform | "Droids" agents for refactors, migrations, deployments | Proprietary | Multi-model (nv) | Funding rounds: $150M (2026-04, $1.5B valuation), $120M (2026-07, $4B), $200M (2026-09, $5B). "#1 Terminal-Bench" (vendor claim, 2025) | n/a | **Medium** (enterprise target) | [Factory, Series C](https://factory.ai/news/series-c) [vendor blog, excerpt]; [TFN, 2026-09](https://techfundingnews.com/factory-jumps-to-5b-in-5-months-with-200m-for-its-ai-droids/) [press, excerpt]; [BusinessWire, 2025-09-25](https://www.businesswire.com/news/home/20250925993478/en/Factory-Unleashes-the-Droids-Raises-$50-Million-Series-B-from-NEA-Sequoia-Capital-NVIDIA-and-J.P.-Morgan) [vendor blog] |
| **Devin / Devin Desktop** (Cognition) | IDE (formerly Windsurf) + cloud agent | Kanban "command center" for local and cloud agents; Spaces (context shared between agents); ACP support | Proprietary | Devin Cloud from the $20 Pro plan | Windsurf renamed **Devin Desktop on 2026-06-02**. Cascade end of life on 2026-07-01, replaced by Devin Local | n/a | **Medium** | [Devin blog, 2026-06](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, excerpt]; [FAQ](https://docs.devin.ai/desktop/devin-desktop-faq) [official docs, excerpt] |
| **Jules** (Google) | Asynchronous cloud agent | GitHub issue → VM → plan → PR | Proprietary | Gemini 3.1 Pro (nv). Quotas: 15, 100 or 300 tasks/day depending on the plan (nv) | **Contradiction**: "out of beta" in 2025-08 (TechCrunch) vs "GA at I/O 2026" (blog) | n/a | **Low-medium** | [TechCrunch, 2025-08-06](https://techcrunch.com/2025/08/06/googles-ai-coding-agent-jules-is-now-out-of-beta) [press, excerpt]; [abhs.in](https://www.abhs.in/blog/google-io-2026-developer-keynote-jules-coding-agent-managed-agents-code-mender-tpu8) [community, excerpt] |
| **Kiro** (AWS) | IDE (+ mobile) | IDE centered on spec-driven development (see §2) | Proprietary | Claude models via Bedrock | AWS Summit NY (2026-06): **Kiro Mobile** (iOS) and **Pro Max** tier. Launch dates **contradictory** across secondary sources (re:Invent vs "international launch 2026-05-07") | n/a | **Medium** (SDD reference) | [The Register, 2026-06-17](https://www.theregister.com/devops/2026/06/17/aws-hypes-continuous-agentic-devops-puts-kiro-in-your-pocket/5256365) [press, excerpt]; [TechTimes, 2026-06-17](https://www.techtimes.com/articles/318546/20260617/aws-summit-new-york-2026-kiro-brings-aerospace-spec-standards-ai-coding.htm) [press, excerpt] |
| **Warp** | Terminal → "agentic development environment" | Warp agents. Hosts third-party CLI agents (Claude Code, Codex, Gemini CLI). "Warp Factories" (cloud software factories) | **Open-source client: AGPL-3.0, UI crates in MIT** | OpenAI presented as "founding sponsor" of the open-sourcing | Recent open-sourcing (date nv) | 65.1k | **Medium** | [repo](https://github.com/warpdotdev/warp) [official docs] |
| **Zed** | Editor (Rust) | Multiplayer editor. **Origin of ACP** (Agent Client Protocol) | GPL-3.0-or-later + Apache-2.0 components | macOS/Linux/Windows | Active | 90.7k | **Medium** (ACP client) | [repo](https://github.com/zed-industries/zed); [ACP](https://github.com/agentclientprotocol/agent-client-protocol) [official docs] |
| **OpenHands** (formerly All-Hands-AI) | Self-hostable platform (Agent Canvas, Agent Server REST, Software Agent SDK, Automation Server, CLI, Cloud) | Autonomous dev agents. Also runs **Claude Code, Codex and Gemini via ACP** | MIT | Any LLM ("LLM Profiles") | v1.22.0 | 88.9k | **Medium-high**. Self-hostable cloud agent platform | [repo](https://github.com/OpenHands/OpenHands) [official docs] |
| **Pi** (Mario Zechner / Earendil; `earendil-works/pi`) | Toolkit + CLI | Minimalist: unified LLM API, agent runtime, TUI. "Minimal system prompt, few tools, extensions". **No built-in permission restrictions** (containerize) | MIT | Multi-provider | Active. Harness used by qm, Sculptor, Archon, Gas Town, Omnigent | 108.7k | **Medium**. Minimal base for an in-house harness | [repo](https://github.com/earendil-works/pi) [official docs] |
| **Grok Build** (SpaceXAI / xAI) | CLI/TUI (Rust) | Full-screen harness. ACP, MCP, skills, plugins, sandbox, checkpoints. Headless mode | Apache-2.0 (no external contributions) | Models not specified | Repository created on **2026-07-14** | 27.0k | **To watch** (linked to Cursor/SpaceX) | [repo](https://github.com/xai-org/grok-build) [official docs] |
| **DeepSeek Harness (dsh)** | CLI + web UI | "Everything is a plugin" (Cordis architecture) | MIT | Models not specified | **Developer preview**, repository created on **2026-08-13**. Already integrated into Spec Kit | 233.9k | **To watch** | [repo](https://github.com/deepseek-ai/deepseek-harness) [official docs] |
| **Kimi Code CLI** (Moonshot) | CLI (TS) | Replaces the Python Kimi CLI (archived) | Neither MIT nor Apache-2.0 (exact license nv) | Kimi | Repository created on 2026-05-22 | 7.6k | Low | [kimi-code](https://github.com/MoonshotAI/kimi-code); [kimi-cli archived](https://github.com/MoonshotAI/kimi-cli) [official docs] |
| **Mistral Vibe** | CLI | Minimal CLI agent | Apache-2.0 | Mistral | Created on 2025-12-08 | 5.0k | Low-medium (EU sovereignty) | [repo](https://github.com/mistralai/mistral-vibe) [official docs] |
| **Continue** | IDE + CLI | "Open-source coding agent" | Apache-2.0 | Multi | Active | 36.0k | Low-medium | [repo](https://github.com/continuedev/continue) [official docs] |
| **ZCode** (Z.ai) / **MiMo Code** (Xiaomi) | CLI | Harnesses from Chinese model vendors | ZCode: Apache-2.0; MiMo: MIT | GLM / MiMo | Created on 2026-09-20 (ZCode) and 2026-06-10 (MiMo) | 6.4k / 13.4k | To watch | [ZCode](https://github.com/zai-org/ZCode); [MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code) [official docs] |
| **Hermes Agent** (Nous Research) / **OpenClaw** | Personal agents | Hermes: learning loop that creates and refines its own skills (compatible with agentskills.io). OpenClaw: general-purpose assistant | Hermes: MIT | Multi-provider; messaging apps (Slack, Telegram…) | Active, very popular | 248.2k / 390.3k | Outside core coding. Interest: self-learned skills model | [Hermes](https://github.com/NousResearch/hermes-agent); [OpenClaw](https://github.com/openclaw/openclaw) [official docs] |

**Defining events (2026 timeline)**
- **January–March 2026: Claude subscriptions blocked in third-party harnesses.**
  - OpenCode issues report loss of access through Claude Pro/Max subscriptions: "The Claude Subscription Issue is back" (Jan 14), "Anthropic Subscription Key not working anymore" (Jan 28), "Claude code 0auth broked!?" (Mar 19). — [#8544](https://github.com/anomalyco/opencode/issues/8544), [#10937](https://github.com/anomalyco/opencode/issues/10937), [#18267](https://github.com/anomalyco/opencode/issues/18267) [community]
  - OmO's README claims: "Anthropic blocked OpenCode because of us." — [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) [official docs of the project, claim]
  - No official explanation from Anthropic is cited in thread #8544.
- **April–May 2026: Roo Code shutdown.** "We don't believe IDEs are the future of coding." Roo Code claims 3M cumulative downloads. — [vibecodinghub](https://vibecodinghub.org/blog/roo-code-shutdown) [community, excerpt]; [archived repo](https://github.com/RooCodeInc/Roo-Code)
- **2026-05-19 to 2026-06-18: Gemini CLI → Antigravity CLI transition.**
  - The Gemini CLI repository "remains available… Apache 2.0". The replacement is proprietary.
  - Reactions: "we're making the project closed source", complaints about Antigravity's token consumption. — [Discussion #27274](https://github.com/google-gemini/gemini-cli/discussions/27274) [official docs + community]
  - **Contradiction**: the Gemini CLI README still mentions the free tier (60 req/min, 1,000 req/day), whereas the official announcement ends it. — [README](https://github.com/google-gemini/gemini-cli)
- **2026-06-02: Windsurf becomes Devin Desktop**; Cascade reaches end of life on July 1. — [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, excerpt]
- **2026-08-14: SpaceX completes the acquisition of Anysphere/Cursor** (about 391M Class A shares, SpaceXAI subsidiary). — [Seeking Alpha](https://seekingalpha.com/news/4633335-spacex-completes-60b-acquisition-of-cursor-as-musk-led-firm-tries-to-gain-edge-in-ai-coding) [press, excerpt]
  - Initial announcement: [Quartz](https://qz.com/spacex-buying-cursor-anysphere-60-billion-deal-061626) [press, excerpt; announcement date nv]
- **Multi-harness by default in repositories.** The Zed repository maintains `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and `.agents/skills` at the same time. — [zed](https://github.com/zed-industries/zed) [official docs]

### Inferences
- **High churn.** In nine months, one agent shut down (Roo), another was withdrawn from individual users (Gemini CLI), an IDE was renamed and lost its agent (Windsurf/Cascade), a leader changed owner (Cursor), and Anthropic restricted third-party access. An agency's methodological investments should therefore target **portable artifacts** (Markdown, Agent Skills, MCP), not a specific harness.
- **Tiers for a multi-platform setup (proposal)**:
  - **T1**: Claude Code, Codex CLI, OpenCode; Copilot CLI if the client is on GitHub.
  - **T2**: Cline or Kilo (open IDEs), Goose (neutral governance), OpenHands (self-hosting), Pi (minimal base).
  - **To watch**: `agy`, DeepSeek Harness, Grok Build, Devin Desktop (ACP), Warp (now open source).
  - **To avoid**: Roo, Aider (stagnant), Gemini CLI on the consumer offering.
- **Range of licenses to check** for agency use: AGPL (Warp, Claude Squad), FSL (Crush), SUL-1.0 (OmO), Commons Clause (Task Master), ELv2 (Phoenix). For internal use it generally has no effect; it is problematic if the agency redistributes or hosts the tool for its clients. Point to be validated legally.
- **Unreliable stars in 2026.** DeepSeek Harness exceeds 233k stars in six weeks; ponytail (§7) 144k in three months; Hermes has 44k open issues. These values should not serve as a selection criterion. Inference: no source on possible manipulation.

### Gaps
- **Cursor**: 2026 product (versions, Composer, cloud agents, model policy after the acquisition) not consulted (cursor.com blocked). The status of Grok 4.6 as a "first-party" model relies on an aggregator.
- **Kiro**: exact workings of specs and the CLI not consulted (kiro.dev blocked). Contradictory launch dates.
- **Codex**: OpenTelemetry export, 2026 plugins/hooks system and multi-provider policy not verified (developers.openai.com blocked; `docs/config.md` points to the external doc).
- **Copilot "Agent HQ"** (third-party agents in GitHub): not verified in 2026.
- **Not covered**: JetBrains (Junie or successor), Augment/Auggie (repository of only 280 stars), Trae, Replit, Tabnine, Antigravity IDE.
- "Muse" / "Muse Code", cited by Superpowers and Spec Kit: not identified.
- AGENTS.md support by Claude Code: not verified.
- Official reason for the Anthropic blocks of January 2026: not found.

---

## 2. Harnesses and methods: principle, roles, artifacts, adaptation, platforms, criticisms

### Takeaway
The most widely adopted methods fall into four families, and all converge on **versioned Markdown artifacts** and **multi-harness distribution**:
1. **Spec-driven**: Spec Kit, OpenSpec, Kiro, Agent OS, GSD, BMAD.
2. **Discipline through skills**: Superpowers, Compound Engineering.
3. **Multi-agent orchestration and memory**: OmO, Gas Town + Beads, ccpm, Task Master.
4. **Autonomous loops**: Ralph.

Distribution goes through skills following the Agent Skills standard, plugins or "integration keys". Superpowers announces 15 hosts, BMAD 42 platforms, Compound Engineering 14 hosts, OpenSpec more than 30 tools.

The documented criticisms concern:
- the verbosity and the "illusion of work" of specs;
- the lack of a lightweight path for small tasks;
- evolving specs on an existing system (brownfield);
- the token costs of multi-agent approaches.

### Cited Findings

**Table B: methods and harnesses (one row per tool)**

| Method / harness | Principle | Roles | Artifacts produced | Adaptation (project type or scale) | Platforms | License | Status / stars | Criticisms / limits | Sources |
|---|---|---|---|---|---|---|---|---|---|
| **Superpowers** (obra / Jesse Vincent) | Skills library + mandatory workflow: brainstorming (Socratic) → git worktree → plan (2–5 min tasks with exact paths) → subagent-driven development (review per task) → TDD RED-GREEN-REFACTOR → code review → branch closure. Principles: "TDD, systematic over ad-hoc, complexity reduction" | No personas; implementer and reviewer subagents | Design, plan, TDD commits | New skills via the *writing-skills* guide; they must work on all hosts. No profiles by project type | Claude Code, Codex (app/CLI), Cursor, Devin CLI, Factory Droid, Gemini CLI, Copilot CLI, Grok Build, Kimi Code, OpenCode, Pi, Qwen Code, Hermes, Antigravity, Muse | MIT | 290.4k; eval harness `superpowers-evals` | No published criticism found (gap) | [repo](https://github.com/obra/superpowers) [official docs] |
| **BMAD-METHOD** | "Agile AI-driven development", human at the controls. Loop Clarify → Plan → Build & Verify → Learn & Adjust | At least: Analyst (Mary), PM (John), Architect (Winston), Developer (Amelia, who also covers sprint planning and epic retrospective), UX (Sally) | Brief, PRD, architecture, epics/stories, sprint plan. Phase 4 = `sprint-planning → build → code-review` since v6.11 | **Scale-adaptive**: direct implementation for clear changes, deep planning otherwise. In v6.12, "Build" decides the ceremony level after investigation. **Modules**: Builder, Creative Intelligence Suite, Test Architect, Loop, Game Dev Studio. Personas customizable via `customize.toml` "without changing who the agent is". Layered TOML configuration | 42 platforms (v6.10): Claude Code plugin, Codex marketplace, Cursor via Skills CLI, Amp, OpenHands… | MIT | v6.12.0 (2026-09-04); v6.11.0 (Aug 10); v6.10.0 (July 3); 53.4k | v6.11 reduces the core from 14 to 8 skills (sign of earlier complexity, inference). Frequent breaking changes | [repo](https://github.com/bmad-code-org/BMAD-METHOD); [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases); [docs/fr/reference/agents.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/agents.md); [customize.toml](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/bmad-agent-architect/customize.toml) [official docs] |
| **Spec Kit** (GitHub) | SDD in three independent workflows: SDD, bug-fix, idea-assessment. Commands `/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement`, `-converge` | No personas; "bundles" group a role-based setup | `constitution.md`, `spec.md`, `plan.md`, `tasks.md`, convergence reports; verdict go / needs-clarification / kill (idea-assessment) | **Extensions** (community catalog: Jira Mirror, DocGuard, Ralph Loop…). **Presets** (governance: "Secure Development Assurance", "OpenUP", "Autonomous Run"). **Workflows** with "slots". **Bundles**. Project-local overrides | Copilot by default (skills mode) + "integration keys": Antigravity (`agy`), DeepSeek Harness, Muse Code, Docker Agent…; Python 3.11+ and uv required | MIT | 1.0.10 (2026-09-22); 138.5k | Issue #75: "SpecKit creates the illusion of work, generating a bunch of text". #1174: "tinySpec" proposal for small tasks. #1191 and #916: hard to evolve existing specs | [repo](https://github.com/github/spec-kit); [releases](https://github.com/github/spec-kit/releases) [official docs]; [#75](https://github.com/github/spec-kit/issues/75), [#1174](https://github.com/github/spec-kit/issues/1174), [#1191](https://github.com/github/spec-kit/issues/1191), [#916](https://github.com/github/spec-kit/issues/916) [community] |
| **OpenSpec** (Fission AI) | Lightweight SDD. "Fluid over rigid", "brownfield-first", "agreement before code". Commands `/opsx:explore`, `:propose`, `:apply`, `:archive` | — | `openspec/specs/` (current reference); `openspec/changes/<change>/{proposal.md, specs/ (deltas), design.md, tasks.md}`; archiving | No phase gates; `explore` reads the existing code | 30+ assistants; invocation syntax specific to each tool; Node ≥ 20.19 | MIT | 69.9k | Presents itself as lighter than Spec Kit ("rigid gates") and more open than Kiro ("proprietary IDE, Claude only"): **vendor claims** | [repo](https://github.com/Fission-AI/OpenSpec) [official docs] |
| **Kiro specs** (AWS) | Spec before code, integrated into the IDE | — | `requirements.md` (EARS notation), `design.md`, `tasks.md`; "steering" files (nv) | nv | Kiro IDE (+ mobile); Claude via Bedrock | Proprietary | see Table A | IDE lock-in (criticism voiced by OpenSpec) | [digitalapplied](https://www.digitalapplied.com/blog/amazon-kiro-aws-agentic-ide-complete-guide) [community, excerpt] |
| **Agent OS** (Builder Methods) | Three pillars: "Standards Discovery" (extract conventions from the code), "Standards Deployment" (inject the relevant standards depending on context), "Spec Shaping" | — | Standards, specs, `config.yml`, `profiles/` | **Per-stack profiles** (`profiles/default/global`), "any language, any framework" | Claude Code, Cursor, Antigravity, others | MIT | 5.4k | — | [repo](https://github.com/buildermethods/agent-os) [official docs] |
| **GSD / GSD Core** (TÂCHES → open-gsd) | Meta-prompting and context engineering: Discuss → Plan → Execute → Verify → Ship, "one phase at a time" to counter context degradation | — | `PROJECT.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`, phase folders, plans | Phases and milestones | Claude Code, OpenCode, Antigravity CLI, Kimi, Kilo, Codex, Copilot, Cursor, Windsurf | MIT | Original repository **archived on 2026-06-26** (64.5k) → `open-gsd/gsd-core` (9.8k, created on 2026-05-22) | Project governance instability | [old repo](https://github.com/gsd-build/get-shit-done); [gsd-core](https://github.com/open-gsd/gsd-core) [official docs] |
| **Compound Engineering** (Every) | "Each unit of engineering work should make subsequent units easier". Loop brainstorm → plan → work → simplify → review (multi-agent) → **compound** (codify the learnings). "80% planning and review, 20% execution" | Specialized review agents | Capitalized documentation | Project-specific learnings, capitalized at each cycle | 14 hosts (Claude Code, Codex, Cursor, Cline, Grok Build, Kimi Code, Devin CLI, Copilot, OpenCode, Pi, omp…) through **automatic format conversion** | MIT | 25.2k; 36 skills | — | [repo](https://github.com/EveryInc/compound-engineering-plugin) [official docs] |
| **SuperClaude** | Claude Code configuration through injection of behavioral instructions | 20 agents, 7 behavioral modes | — | 30 commands, 8 MCP integrations | **Claude Code only**. Plugin system planned for v5, "no ETA" | MIT | v4.3.0; 23.9k | Single-platform | [repo](https://github.com/SuperClaude-Org/SuperClaude_Framework) [official docs] |
| **oh-my-openagent (OmO)**, formerly oh-my-opencode | Multi-model orchestration: "The future isn't picking one winner; it's orchestrating them all." Keyword `ultrawork`/`ulw` | Orchestrator, Ultrawork Planner, Architect Consult, Librarian, Explore, Multimodal Looker, background agents. Team Mode: one lead + up to 8 agents | — | **Routing by task category** (`ultrabrain`, `deep-*`, `visual-engineering`, `quick`) and prompts tuned per model family | OpenCode (Ultimate edition); Claude Code compatibility layer; Codex CLI (Light edition); OmO Native (beta) | **SUL-1.0** (source-available) | 69.3k | Telemetry enabled by default (opt-out). The author reports having spent **$24,000 in tokens**. Package name confusion | [repo](https://github.com/code-yeongyu/oh-my-openagent) [official docs] |
| **Task Master** (Hamster) | PRD → `tasks.json`: complexity analysis, dependencies; MCP server (36 tools) | — | `tasks.json` | — | Cursor, Windsurf, VS Code, Q Developer CLI, Claude Code, Codex CLI; 10+ model providers | **MIT + Commons Clause** | 28.1k | Non-OSI license | [repo](https://github.com/eyaltoledano/claude-task-master) [official docs] |
| **ccpm** (Automaze) | "Every line of code must trace back to a specification." PRD → epic → GitHub Issues → worktrees → parallel agents; standup reports via scripts | — | PRD, epics, tasks, GitHub issues | — | v2 = harness-independent Agent Skill: Claude Code, Factory, Codex, OpenCode, Amp, Cursor | MIT | 8.4k | v1 (`/pm:*` commands) is archived | [repo](https://github.com/automazeio/ccpm) [official docs] |
| **Beads (bd)** | Graph-based issue tracker backed by Dolt, serving as the agent's memory: `bd ready`, atomic `--claim`, dependencies, `bd prime`, `bd remember` | — | `.beads/` (Dolt), `issues.jsonl` export | — | Claude Code, Codex, Droid, Cursor… (`bd setup --list`) | MIT | 27.4k; moved from `steveyegge` to `gastownhall` | — | [repo](https://github.com/gastownhall/beads) [official docs] |
| **Gas Town** | "Multi-agent workspace manager": persistent state in git hooks (worktrees) | Mayor (coordination), Polecats (workers), Crew (human), Witness (health per rig), Deacon (cross-cutting supervisor), Refinery (bisecting merge queue) | Convoys, beads, hooks, **molecules** (workflow templates), rigs | Molecules serve as templates | Claude Code (default), Copilot, Codex, Gemini, Cursor, Kiro + presets (auggie, amp, opencode, pi, omp) | MIT | 18.2k | Requires a Scheduler "to prevent API rate limit exhaustion". Heavy prerequisites (Go, Dolt, tmux) | [repo](https://github.com/gastownhall/gastown) [official docs] |
| **Ralph loop** (G. Huntley's pattern) | Loop where each iteration starts a fresh instance with a **blank context**, until the PRD is done. Memory = git + `progress.txt` + `prd.json`, and AGENTS.md enriched at each iteration | — | `prd.json`, `progress.txt`, commits, AGENTS.md | — | snarktank/ralph: Amp (default), Claude Code. Official plugin **`ralph-loop`** (Claude Code). ralph-orchestrator (Rust, multi-CLI, 3.2k). Spec Kit extension "Ralph Loop" | MIT (snarktank) | 21.8k | "Stories must fit within a single context window". Requires feedback loops (typecheck, tests, CI), otherwise errors accumulate from one iteration to the next | [snarktank/ralph](https://github.com/snarktank/ralph); [ralph-loop plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop); [ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator) [official docs] |
| **Archon** (coleam00) | "Harness builder": deterministic YAML workflows (plan, implementation, validation, review, PR) | — | `.archon/workflows/<pack>/<workflow>/` | **A workflow in the repository replaces the packaged default of the same name** | Claude Code, Codex, Pi | MIT | 23.5k; pivot from v1 (RAG and task management) | — | [repo](https://github.com/coleam00/Archon) [official docs] |
| **Claude Code plugins and marketplaces** | Versioned package: skills, agents, hooks, `.mcp.json`, `.lsp.json`, monitors, `bin/`, `settings.json` (activates an agent as the main thread) | — | `.claude-plugin/plugin.json`, `marketplace.json` | Private team marketplaces; managed settings. **`claude plugin eval`** compares the plugin to a no-plugin baseline (2026-09) | Claude Code (other methods reuse the format through conversion) | — | `claude-plugins-official` (curated, 36.6k) + `claude-community` (after review) | — | [plugins doc](https://code.claude.com/docs/en/plugins) [official docs] |
| **Conductor** (Google extension) | SDD: specify, plan, implement | — | — | — | Antigravity, Claude Code | Apache-2.0 | 3.7k | — | [repo](https://github.com/gemini-cli-extensions/conductor) [official docs] |
| **ruflo** (formerly claude-flow) | Multi-agent "swarms", adaptive memory, federation | — | — | — | Claude Code, Codex, Hermes… | MIT | 73.1k | Very marketing-heavy messaging ("The original agent harness") | [repo](https://github.com/ruvnet/ruflo) [official docs] |
| **wshobson/agents** | Multi-harness plugin marketplace | — | — | — | Claude Code, Codex, Cursor, OpenCode, Copilot, Antigravity, Pi | nv | 39.9k | — | [repo](https://github.com/wshobson/agents) [official docs] |

**Interoperability standards** (the common "bus" of the methods)
- **Agent Skills.** A folder contains a `SKILL.md` (name, description, instructions) and, optionally, scripts, references and assets. Progressive loading (*progressive disclosure*) in three stages: discovery → activation → execution. Format "originally developed by Anthropic, released as an open standard". — [agentskills/agentskills](https://github.com/agentskills/agentskills) (Apache-2.0, 25.6k) [official docs]; [anthropics/skills](https://github.com/anthropics/skills) (177.7k) [official docs]
- **AGENTS.md**: "a simple, open format for guiding coding agents". MIT license, 24.6k stars. The README does not mention governance. — [agentsmd/agents.md](https://github.com/agentsmd/agents.md) [official docs]
- **ACP (Agent Client Protocol)**: standardizes editor ↔ agent communication. Apache-2.0; Kotlin, Java, Python, Rust and TypeScript SDKs. Adopted by Goose, Grok Build, OpenHands (which runs Claude Code, Codex and Gemini via ACP) and Devin Desktop [excerpt]. — [ACP](https://github.com/agentclientprotocol/agent-client-protocol); [OpenHands](https://github.com/OpenHands/OpenHands); [Grok Build](https://github.com/xai-org/grok-build) [official docs]
- **Neutral governance.** Goose is part of the **Agentic AI Foundation** (Linux Foundation). — [goose](https://github.com/aaif-goose/goose) [official docs]

### Inferences
- **Emerging consensus.** The most recent methods (BMAD v6.11–6.12, Superpowers, Compound Engineering, ccpm v2, GSD Core) have restructured **into portable skills**, abandoning tool-specific commands. The "Agent Skills + AGENTS.md + MCP" combination is becoming the de facto lowest common denominator.
- **Tension between rigor and ceremony cost.** Spec Kit (heavy) and OpenSpec (light) sit at opposite ends. BMAD attempts automatic arbitration ("Build determines the ceremony"). Spec Kit issues show the question is open among practitioners.
- **"Agile" roles are compressing.** In BMAD, the Dev absorbs sprint planning and retrospective; Superpowers does without personas. Value seems to shift from personas to **checkpoints**: TDD, review, verification before completion. This is an inference, with no evaluation available.
- **Two paths for project memory**: Markdown state files (GSD, Ralph, OpenSpec) or a transactional graph (Beads/Dolt). For multi-session client projects, this is an architecture choice to test in the POC.

### Gaps
- **Published criticisms of SDD.** B. Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl" (martinfowler.com, 2025-10) and Marmelab ("The waterfall strikes back", 2025-11) could not be consulted (blocked domains). To be retrieved for the synthesis; not cited here for lack of verification.
- **Evaluation.** No independent, measured comparison of BMAD, Spec Kit, OpenSpec, Superpowers or GSD on the same task set was found. The only "evidence" is stars and vendor claims.
- **Kiro**: steering files and hooks not verified. **Tessl** (specs registry) not covered.
- **Agentic AI Foundation**: whether AGENTS.md and MCP belong to the AAIF was not verified in this research; only Goose is confirmed.
- **Full list of BMAD v6.12 agents**: only five roles were seen; Test Architect, Tech Writer, etc. remain nv.

---

## 3. Generic core + specialization by project type: how existing methods go about it

### Takeaway
No method offers an **explicit taxonomy of "project types"** such as brochure site, e-commerce, mobile app or data pipeline. Specialization works through **twelve generic mechanisms** that can be combined: hierarchical context, constitution, presets and bundles, domain modules, stack profiles, overridable personas, skills, workflows with local override, adaptive ceremony, model routing by role, persistent memory and multi-harness packaging. The most mature ones for a "core + packs" approach are **Spec Kit presets and bundles**, **BMAD modules and personas**, **Agent OS profiles**, **Archon workflow packs** and **Claude Code plugins and marketplaces**, which also offer evaluation against a baseline.

### Cited Findings

| # | Specialization mechanism | Where (examples) | Granularity | Portability | Sources |
|---|---|---|---|---|---|
| 1 | **Hierarchical context** (project instruction files, then subfolder) | AGENTS.md (Codex, Crush, Zed…), CLAUDE.md, GEMINI.md, CRUSH.md; AGENT.md in Amp [excerpt]; "steering" in Kiro (nv) | Project and directory | High if AGENTS.md. Several files coexist in practice (Zed) | [zed](https://github.com/zed-industries/zed); [crush](https://github.com/charmbracelet/crush) [official docs] |
| 2 | **Constitution and governance** | Spec Kit: `constitution.md` + **governance presets** ("Secure Development Assurance", "OpenUP", "Autonomous Run") | Organization and project | Medium (Spec Kit + integration keys) | [spec-kit releases](https://github.com/github/spec-kit/releases) [official docs] |
| 3 | **Bundles per role / local overrides** | Spec Kit: "Extensions add capabilities, presets adapt existing behavior, workflows automate steps, and bundles package a role-based setup", with project-local overrides | Role and project | Medium | [spec-kit](https://github.com/github/spec-kit) [official docs] |
| 4 | **Domain modules** (expansion packs) | BMAD: Game Dev Studio, Creative Intelligence Suite, Test Architect, Loop; **Builder** to create your own modules | Domain | High (42 platforms) | [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) [official docs] |
| 5 | **Stack profiles and standards extracted from the code** | Agent OS: `profiles/`, "Standards Discovery" then contextual "Deployment" | Technical stack | Medium | [agent-os](https://github.com/buildermethods/agent-os) [official docs] |
| 6 | **Overridable personas with a fixed identity** | BMAD `customize.toml`: "Customize the persona and menu… without changing who the agent is"; layered TOML configuration (v6.11) | Role | High | [customize.toml](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/bmad-agent-architect/customize.toml); [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases) [official docs] |
| 7 | **Skills as the unit of specialization** | Agent Skills (progressive disclosure); Superpowers *writing-skills*; Claude Code plugins (skills, agents, hooks, MCP, LSP, `settings.json` that sets the main agent); `/skill-doctor` measures the context cost of each skill | Task or capability | High | [agentskills](https://github.com/agentskills/agentskills); [plugins](https://code.claude.com/docs/en/plugins); [What's new, week 36](https://code.claude.com/docs/en/whats-new) [official docs] |
| 8 | **Workflow-as-code with override** | Archon: `.archon/workflows/<pack>/…`, the repository replaces the defaults. Spec Kit: workflows and "workflow slots". Gas Town: molecules. Claude Code: "dynamic workflows" (tens to hundreds of subagents driven by a script, 2026-05) | Process | Medium | [Archon](https://github.com/coleam00/Archon); [gastown](https://github.com/gastownhall/gastown); [What's new, week 22](https://code.claude.com/docs/en/whats-new) [official docs] |
| 9 | **Scale-adapted ceremony** | BMAD: direct implementation vs deep planning, "Build" judges after investigation (v6.12). "tinySpec" proposal in Spec Kit (#1174). OpenSpec without gates. GSD one phase at a time | Size and risk of the change | — | [BMAD releases](https://github.com/bmad-code-org/BMAD-METHOD/releases); [#1174](https://github.com/github/spec-kit/issues/1174); [OpenSpec](https://github.com/Fission-AI/OpenSpec) |
| 10 | **Model routing by role or category** | OmO: categories `ultrabrain` / `deep` / `visual-engineering` / `quick`. CrewAI: `llm_overlay` to route roles to models. Claude Code: model per teammate (spawn prompt > definition > environment variable > lead), `fallbackModel` (up to 3) | Role | Low (specific to each tool) | [OmO](https://github.com/code-yeongyu/oh-my-openagent); [crewAI releases](https://github.com/crewAIInc/crewAI/releases); [agent teams](https://code.claude.com/docs/en/agent-teams) [official docs] |
| 11 | **Persistent memory and state** as carriers of specifics | Beads (`bd remember`, `bd prime`); GSD (`STATE.md`, `ROADMAP.md`); Ralph (`progress.txt` + enriched AGENTS.md); OpenSpec (specs baseline); "compound" step of Compound Engineering | Project | High (files) | [beads](https://github.com/gastownhall/beads); [gsd-core](https://github.com/open-gsd/gsd-core); [ralph](https://github.com/snarktank/ralph); [compound](https://github.com/EveryInc/compound-engineering-plugin) |
| 12 | **Multi-harness packaging and meta-harness** | Format conversion (Compound Engineering, 14 hosts; Superpowers, 15); multi-harness marketplace (wshobson); meta-harnesses that abstract the harness itself (Omnigent, qm, §4) | Distribution | High | [compound](https://github.com/EveryInc/compound-engineering-plugin); [superpowers](https://github.com/obra/superpowers); [omnigent](https://github.com/omnigent-ai/omnigent) |
| + | **Self-improvement and skill optimization** | GEPA `optimize_anything`, shipped as an Agent Skill: 55% → 82% on Jinja via self-learned skills (project claim). Hermes creates its own skills. autoharness distills skills from sessions. `claude plugin eval` | Skill × model | Medium | [gepa](https://github.com/gepa-ai/gepa); [hermes-agent](https://github.com/NousResearch/hermes-agent); [autoharness](https://github.com/tigerless-labs/autoharness); [What's new, week 37](https://code.claude.com/docs/en/whats-new) |

### Inferences
- **Implicit "core + packs" architecture.** The state of the art suggests three layers.
  1. **Generic core** independent of the harness: short cycle (clarify → plan → implement with TDD and review → verify → capitalize), Markdown artifacts (spec/proposal, plan/tasks, state/progress), standards (AGENTS.md, Agent Skills, MCP).
  2. **Project-type packs**: the equivalent of a Spec Kit preset or bundle, a BMAD module, an Agent OS profile, an Archon workflow pack or a Claude Code plugin. They group constraints, domain skills, quality gates and model choices.
  3. **Harness adapters**: format conversion in the manner of Compound Engineering or Superpowers.
- **The "project type" is rarely the right unit on its own.** Methods specialize along four orthogonal axes: **domain** (BMAD modules), **stack** (Agent OS profiles), **governance / risk** (Spec Kit presets) and **size of the change** (adaptive ceremony). For an agency, a project type would correspond to a **combination** of these axes. This is a hypothesis to test in the POC.
- **Evaluation method precedent.** The "with vs without pack" evaluation, like `claude plugin eval` against a no-plugin baseline, provides a directly reusable protocol for measuring the value of a specialization.

### Gaps
- No source empirically evaluates the contribution of a module, preset or profile relative to the core alone.
- No method found explicitly targets agency projects: multi-client, confidentiality, non-code deliverables such as mockups, content or acceptance testing.
- The **semantic** portability of skills across models (same skill, different behavior depending on the model) is not documented. OmO tunes prompts per model family, which suggests the problem exists.

---

## 4. Parallel orchestration (local, multi-session, cloud)

### Takeaway
Parallelism has **moved from third-party tools into harnesses**: nested and background subagents, cross-session messaging and agent teams (experimental) in Claude Code; agent teams in Cline and Qwen Code; OmO's Team Mode; Devin Desktop's command center. At the same time, several third-party orchestrators have disappeared or been renamed (Vibe Kanban being phased out, Crystal now Nimbalyst). The stable primitives are **git worktree + isolation (container or VM) + shared task queue**. Token cost grows linearly with the number of agents: this is documented by Anthropic.

### Cited Findings

**Table C: parallel orchestration**

| Tool | Type | Principle | License | Supported agents | Status | Stars | Relevance | Sources |
|---|---|---|---|---|---|---|---|---|
| **Claude Code agent teams** | Native, local | A lead and teammates, each in its own context; **shared task list** (file locking, dependencies); JSON **mailbox** (`~/.claude/teams/{team}/inboxes/`); hooks `TeammateIdle`, `TaskCreated`, `TaskCompleted` | Proprietary | Claude | **Experimental** (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Limits: no resumption of in-process teammates, one team per session, no nested teams. "Start with 3–5 teammates". Linear token cost | — | High (reference) | [agent teams](https://code.claude.com/docs/en/agent-teams) [official docs] |
| **Other Claude Code primitives** | Native | Background subagents by default (2026-07), nested up to 5 levels (2026-06), fork mode (2026-08); **cross-session messaging** (2026-08); `claude agents` view (2026-05); dynamic workflows (2026-05); `/goal` (2026-05); cloud Routines (2026-04); **self-hosted environments** in public beta Team/Enterprise (2026-08) | Proprietary | Claude | Active | — | High | [What's new](https://code.claude.com/docs/en/whats-new) [official docs] |
| **Claude Managed Agents** | Cloud, API | Harness managed by Anthropic: sandbox, long-running sessions, memory, multi-agent (research preview), scheduled runs, credentials vault | Proprietary | Claude | Public beta since **2026-04-08**. Price: tokens + **$0.08 per session hour**. Customers cited: Notion, Rakuten, Asana, Sentry, Atlassian… | — | Medium ("product" agents on the client side) | [Claude blog, 2026-04-08](https://claude.com/blog/claude-managed-agents) [vendor blog] |
| **Devin Desktop** | IDE + cloud | Kanban view of all local and cloud agents; Spaces | Proprietary | Devin + ACP agents | Since 2026-06 | — | Medium | [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, excerpt] |
| **Vibe Kanban** (Bloop) | Local app / self-hosted cloud | Kanban + isolated workspaces (worktrees) + diff review + preview | Apache-2.0 | 10+ (Claude Code, Codex, Gemini CLI, Copilot, Amp, Cursor, OpenCode, Droid, Qwen…) | **Phase-out** ("Vibe Kanban is sunsetting") | 28.2k | Low (end of life) | [repo](https://github.com/BloopAI/vibe-kanban) [official docs] |
| **Claude Squad** | TUI | tmux + git worktrees, one branch per session | **AGPL-3.0** | Claude Code, Codex, Gemini, Aider, OpenCode, Amp | Active | 8.5k | Medium | [repo](https://github.com/smtg-ai/claude-squad) [official docs] |
| **Sculptor** (Imbue) | Desktop | Isolated workspaces (clones), review and merge; built-in skills (spec, mocks, bug-fix) | MIT | Claude Code, Pi, any terminal agent | "Experimental research preview"; macOS (Apple Silicon) and Linux | 232 | Low | [repo](https://github.com/imbue-ai/sculptor) [official docs] |
| **container-use** (Dagger) | MCP server | One container + one git branch per agent | Apache-2.0 | Claude Code, Cursor, Goose, VS Code (MCP) | Experimental | 4.0k | Medium (isolation) | [repo](https://github.com/dagger/container-use) [official docs] |
| **Nimbalyst** (formerly Crystal, stravu) | Desktop | Codex and Claude Code sessions in parallel worktrees | nv | Codex, Claude Code | Renamed | 3.1k | Low | [repo](https://github.com/stravu/crystal) [official docs] |
| **cmux** (manaflow) | macOS terminal (Ghostty) | Vertical tabs and notifications for agents | nv | Claude Code, Codex, Gemini, OpenCode, Amp | Created on 2026-01-28 | 27.3k | Low-medium | [repo](https://github.com/manaflow-ai/cmux) [official docs] |
| **Superset** / **Emdash** | Agentic IDE / ADE | Orchestrate many agents in parallel ("100+" announced by Superset); Emdash open source (YC W26), Jira/Linear integrations | nv | Multi | Active | 14.5k / 5.8k | Low-medium | [Superset](https://github.com/superset-sh/superset); [Emdash](https://github.com/generalaction/emdash) [official docs] |
| **Omnigent** | Meta-harness | Common orchestration layer on top of Claude Code, Codex, Cursor, OpenCode, Hermes, Pi, Antigravity, OpenClaw, Grok Build, Devin and YAML agents. Policies (shell, token budget), sandboxes (Modal, Daytona, K8s), shared sessions | Apache-2.0 | 10+ harnesses | Created on 2026-06-11 | 10.2k | **Medium** (harness abstraction) | [repo](https://github.com/omnigent-ai/omnigent) [official docs] |
| **qm** (Y Combinator, `yc-software`) | "Multiplayer" harness (Slack + web) | Isolated workspace per employee, collaboration in channels; memory, files, permissions and sandboxes per user or room; crons and webhooks | MIT | Pi, OpenCode, Codex, Claude Code | Created on 2026-07-29 | 15.2k | Medium ("team agent" model) | [repo](https://github.com/yc-software/qm) [official docs] |
| **Omnara** | Durable agents | "Open-source alternative to Claude Managed Agents" | nv | Multi | Active | 2.9k | Low | [repo](https://github.com/omnara-ai/omnara) [official docs] |
| **Gas Town / OmO Team Mode / Cline / Qwen Code** | Built into harnesses | See §1–2: Mayor/Polecats; lead + 8 agents; "multi-agent teams"; "Agent Teams" | — | — | — | — | — | See §1–2 |
| **Vendor cloud agents** | Cloud | Codex cloud (chatgpt.com/codex), Copilot coding agent, Jules, Devin Cloud, Kilo Cloud, OpenHands Cloud, Factory, Cursor (nv) | Proprietary (OpenHands: MIT) | — | See §1 | — | Depends on the client | See §1 |
| **Conductor** (Melty Labs) | Mac app | Parallel agents in worktrees | nv | nv | **Not verified in 2026** (site blocked, no public repository found) | — | nv | — |

### Inferences
- For a POC, **start with the native primitives** (subagents, worktrees, cross-session messaging) and standard isolations (worktree, container via container-use, sandboxes). Third-party orchestrators are volatile: Vibe Kanban is being phased out, Crystal was renamed.
- **Meta-harnesses** (Omnigent, qm) appear in June–July 2026. They address the need of a multi-harness agency (policies, budgets, shared sessions), but have only three months of hindsight.
- Anthropic's recommendations (3 to 5 teammates, start with research and review rather than parallel implementation, avoid concurrent edits to the same file) give **starting hypotheses** for the coordination experiments.

### Gaps
- Conductor (Melty Labs): 2026 status unknown.
- No independent measurement of the throughput or quality gain of parallelism relative to its token overhead (topic of the other "coordination" researcher).
- Licenses of Superset, Emdash, cmux and Nimbalyst: nv.

---

## 5. Frameworks for building your own agents

### Takeaway
All major frameworks are at version ≥ 1 and release at a sustained pace: weekly releases for Microsoft Agent Framework and Pydantic AI in September 2026. The vocabulary has shifted toward **"harness"**, with Deep Agents ("batteries-included agent harness"), the GitHub "harness" topics of OpenAI Agents SDK and Pydantic AI, and trueforge. For a POC centered on project work, the most direct options are:
- the **Claude Agent SDK** (the Claude Code harness as a library, subject to the Commercial Terms);
- **OpenAI Agents SDK** or **Pydantic AI** (multi-provider, sandbox and evaluations);
- **Deep Agents / LangGraph** for durable graphs;
- **DSPy + GEPA** for per-model optimization of prompts and skills.

### Cited Findings

**Table D: frameworks**

| Framework | Languages | License | Version (date) | Key points 2026 | Stars | POC relevance | Sources |
|---|---|---|---|---|---|---|---|
| **Claude Agent SDK** | Python, TS | MIT (SDK); **use governed by the Anthropic Commercial Terms**; embedded Claude Code CLI | nv | `query()`, `ClaudeSDKClient`, custom tools as in-process MCP servers, hooks, subagents, skills, permissions. Renamed from "Claude Code SDK". No agent teams in `-p` / SDK mode | 8.1k (py) / 1.8k (ts) | **High** (reusable Claude harness) | [py](https://github.com/anthropics/claude-agent-sdk-python) [official docs]; [agent teams](https://code.claude.com/docs/en/agent-teams) |
| **Claude Managed Agents** | API | Proprietary | Beta 2026-04 | Hosted harness (see §4) | — | Medium | [blog](https://claude.com/blog/claude-managed-agents) [vendor blog] |
| **OpenAI Agents SDK** | Python, JS | MIT | py v0.22.3 (2026-09-17) | Sandbox: Unix-local isolation, Docker network. Sessions (compaction), realtime/voice, MCP SDK v1 and v2, guardrails with redaction of rejected outputs | 29.7k / 3.9k | High (multi-agent, sandbox, multi-provider nv) | [releases](https://github.com/openai/openai-agents-python/releases) [official docs] |
| **LangGraph + Deep Agents** | Python (+ TS) | MIT | langgraph 1.2.12 (2026-09-21) | `interrupt()` with `response_schema`, `trace_policy`. **Deep Agents**: full harness (planning, filesystem, subagents, memory, skills, HITL) + "Deep Agents Code" CLI; any LLM with tool calling | 42.2k / 29.7k | High (durable graphs, HITL) | [releases](https://github.com/langchain-ai/langgraph/releases); [deepagents](https://github.com/langchain-ai/deepagents) [official docs] |
| **CrewAI** | Python | MIT | v1.15.22 (2026-09-16) | Declarative conversational flows; AMP platform; A2A; `llm_overlay` (routing of roles to models) | 58.9k | Medium (role metaphor) | [releases](https://github.com/crewAIInc/crewAI/releases) [official docs] |
| **Microsoft Agent Framework** | Python, .NET | MIT | py 1.19.0 / .NET 1.22.0 (2026-09-18) | Presented as the convergence of AutoGen and Semantic Kernel (nv in this research: the releases page says nothing about it). Vector stores, MCP, Azure hosting, checkpoints. The AutoGen (61.1k) and SK (28.6k) repositories remain active | 13.7k | Medium (Microsoft clients) | [releases](https://github.com/microsoft/agent-framework/releases); [autogen](https://github.com/microsoft/autogen); [semantic-kernel](https://github.com/microsoft/semantic-kernel) [official docs] |
| **Google ADK** | Python, Java, Kotlin, Go, TypeScript | Apache-2.0 | Release about every 2 weeks (version nv) | Graph-based execution engine (routing, loops, retries); A2A delegation (Task API); MCP; Cloud Run / Vertex AI Agent Engine deployment; "model-agnostic", optimized for Gemini | 21.6k | Medium | [repo](https://github.com/google/adk-python) [official docs] |
| **Pydantic AI** | Python | MIT | **v2.48.0 (2026-09-22)**; v1 branch maintained (v1.107.6, 2026-09-16) | Durable execution (Temporal), `LLMJudge` / `GEval`, OTel per run. **`TypeSafeModel` for Jev** (structured routing, argument filling) | 20.1k | High (typing, evaluations, Jev) | [releases](https://github.com/pydantic/pydantic-ai/releases) [official docs] |
| **Mastra** | TypeScript | Apache-2.0 (core) + **Mastra Enterprise License** (`ee/`) | nv | Agents, workflows (graph), HITL suspend/resume, "Observational Memory", evaluations, routing to 40+ providers, MCP server creation | 28.3k | Medium (the agency's JS stack) | [repo](https://github.com/mastra-ai/mastra) [official docs] |
| **smolagents** (Hugging Face) | Python | Apache-2.0 | v1.26.0 (May 29, year 2026 inferred from the version sequence) | Agents that "think in code"; declining activity | 29.5k | Low | [releases](https://github.com/huggingface/smolagents/releases) [official docs] |
| **DSPy** | Python | MIT | 3.4.0b1 (2026-09-11); 3.3.1 (2026-08-21) | Built-in GEPA (multi-proposal), ReActV2 (native tool calling), "Flex" (program structure optimization), RLM | 38.2k | High for **per-model optimization** | [releases](https://github.com/stanfordnlp/dspy/releases) [official docs] |
| **GEPA** | Python | MIT | nv | Reflective evolution of prompts, code and configs on a Pareto frontier, guided by execution traces ("Actionable Side Information"). `optimize_anything` API. Integrations: DSPy, MLflow, Pydantic AI, Opik, ADK. Shipped as an Agent Skill. Project claims: 35× fewer rollouts than GRPO; MATH 67% → 93%; coding agents 55% → 82% (Jinja); "90× cheaper than Opus 4.1" (Databricks benchmark) | 6.7k | High (adapting skills per model) | [repo](https://github.com/gepa-ai/gepa) [official docs, project figures]; [arXiv 2507.19457](https://arxiv.org/abs/2507.19457) [preprint, not re-consulted] |
| **Pi** (toolkit) | TS | MIT | — | Unified LLM API + agent runtime + TUI: minimal base for an in-house harness | 108.7k | Medium | [repo](https://github.com/earendil-works/pi) |
| **OpenHands Software Agent SDK** | Python (+ TS client) | MIT | v1.22.0 | SDK + agent server + automation; ACP | 88.9k | Medium | [repo](https://github.com/OpenHands/OpenHands) |
| **trueforge** (TrueFoundry) | TS | nv | Created on 2026-07-23 | "The open-source agent harness — the runtime layer that turns an LLM into a working agent" | 5.9k | To watch | [repo](https://github.com/truefoundry/trueforge) [official docs] |

### Inferences
- To test "generic core + specialization" **independently of a commercial CLI**, three bases fit: Pydantic AI, OpenAI Agents SDK and Deep Agents. They are multi-provider, MIT-licensed, with evaluations and OTel. The Claude Agent SDK maximizes fidelity to Claude Code, at the price of model lock-in and the Commercial Terms.
- **DSPy/GEPA** is the only tool-supported approach for **deriving a skill or prompt variant per model** from an evaluator. It is the systematic alternative to prompts hand-tuned per model family (OmO).

### Gaps
- GA (1.0) dates of Microsoft Agent Framework, Pydantic AI v2 and Google ADK not found.
- Official status of AutoGen (maintenance mode or not) not verified.
- Version and license of the Claude Agent TypeScript SDK: nv.
- Publication status of GEPA (conference acceptance): nv.

---

## 6. Observability and usage tracking

### Takeaway
Claude Code has the **most complete native OpenTelemetry** export: metrics, events, traces in beta, with attributes per skill, agent, MCP server and request source, and locking via managed settings. **ccusage** covers more than 18 CLIs from their local logs, but only provides cost estimates. Among self-hostable backends:
- **Langfuse**: MIT, **owned by ClickHouse since January 2026**;
- **Phoenix**: ELv2; it exposes a CLI, skills and an MCP for Claude Code, Cursor and Codex;
- **OpenLIT**: Apache-2.0, native OTLP, observability dedicated to coding agents.

### Cited Findings

**Table E: observability**

| Tool | Type | License | Key points | Stars | Relevance | Sources |
|---|---|---|---|---|---|---|
| **Claude Code OTel** | Native export | — | `CLAUDE_CODE_ENABLE_TELEMETRY=1`. **Metrics**: `session.count`, `lines_of_code.count`, `pull_request.count`, `commit.count`, `cost.usage` (USD), `token.usage` (input, output, cache), `code_edit_tool.decision`, `active_time.total`. **Events**: `user_prompt`, `assistant_response`, `tool_result`, `tool_decision`, `api_request`, `api_error`, correlated by `prompt.id`. **Traces (beta)**: `interaction` → `llm_request` / `tool` / `hook`, `TRACEPARENT` propagation. Attributes `agent.name`, `skill.name`, `mcp_server.name`, `query_source` (main or subagent), optional VCS repository. `OTEL_RESOURCE_ATTRIBUTES` for attribution by team or cost center. Content (prompts, tool outputs) only on opt-in. Managed settings that lock the OTLP destination | — | **High** (POC measurements) | [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) [official docs] |
| **Claude Code `/usage`, `/skill-doctor`** | Built-in | — | `/usage` breaks down plan limits by skill, subagent, plugin and MCP (2026-05). `/skill-doctor` shows the context cost and usage frequency of each skill (2026-09). Cache diagnostics: cache counter (2026-08), likely causes of cache misses (2026-09, aggregator) | — | High | [What's new](https://code.claude.com/docs/en/whats-new) [official docs]; [StationX](https://app.stationx.net/articles/claude-code-september-2026) [community, excerpt] |
| **ccusage** | Local CLI | MIT | Analyzes local JSONL logs. **18+ CLIs**: Claude Code, Codex, OpenCode, Copilot CLI, Gemini CLI, Amp, Droid, Codebuff, Hermes, pi, Goose, OpenClaw, Kilo, Kimi, Qwen, Antigravity, Grok Build, ZCode. Daily, monthly, per-session and 5-hour-block reports; statusline; rewrite in Rust. **Costs estimated from LiteLLM prices, not from official billing** | 18.7k | **High** (homogeneous multi-CLI view) | [repo](https://github.com/ccusage/ccusage) [official docs] |
| **Langfuse** | LLM platform (traces, evaluations, prompts) | MIT (core) + `ee/` | Self-hosting (Docker, K8s/Helm, Terraform). "Since January 2026 we're part of ClickHouse" | 35.0k | High (self-hosted backend) | [repo](https://github.com/langfuse/langfuse) [official docs] |
| **Arize Phoenix** | Observability and evaluation | **ELv2** | Based on OTel and OpenInference; self-hosted. Integration with coding agents (Claude Code, Cursor, Codex) via CLI, prebuilt skills and remote MCP | 11.6k | Medium-high | [repo](https://github.com/Arize-ai/phoenix) [official docs] |
| **OpenLIT** | OTel-native observability | Apache-2.0 | OTLP receiver (4317/4318), ClickHouse backend. Coding agent sessions (prompts, LLM calls, files, shell commands, tokens) for Claude Code, Cursor and Codex. Rules, evaluations | 2.8k | Medium-high | [repo](https://github.com/openlit/openlit) [official docs] |
| **Helicone** | AI gateway + observability | Apache-2.0 | 100+ models, fallback, cost tracking; Docker/Helm self-hosting; active | 6.2k | Medium (cost proxy) | [repo](https://github.com/Helicone/helicone) [official docs] |
| **Opik** (Comet) / **OpenLLMetry** (Traceloop) | Traces and evaluations / OTel instrumentation | Apache-2.0 / Apache-2.0 | Opik integrates GEPA | 22.2k / 7.4k | Medium | [opik](https://github.com/comet-ml/opik); [openllmetry](https://github.com/traceloop/openllmetry); [gepa](https://github.com/gepa-ai/gepa) |
| **LangSmith** | LangChain SaaS | Proprietary (nv) | Trace routing from LangGraph threads (sdk 0.4.4); tracing built into Deep Agents | — | Medium (if LangChain stack) | [langgraph releases](https://github.com/langchain-ai/langgraph/releases); [deepagents](https://github.com/langchain-ai/deepagents) |
| **Copilot usage metrics API** | API | — | Includes the CLI's agentic customizations (2026-09-17) | — | Medium (GitHub clients) | [Changelog](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) [official docs, excerpt] |

### Inferences
- **Realistic measurement stack for the POC**: native OTel from Claude Code to self-hosted OpenLIT, Phoenix or Langfuse, plus ccusage to compare the other CLIs from their logs, plus Copilot usage metrics if needed. The `skill.name` and `agent.name` attributes make it possible to **attribute costs to a specialization** (pack or project type), which is central to the research question.
- **Heterogeneity.** The other CLIs have no documented OTel in this research. Cross-platform comparison will therefore probably rely on local logs and estimates (ccusage), with the bias of LiteLLM prices.

### Gaps
- OTel of Codex, Antigravity/Gemini CLI, Copilot CLI and OpenCode: not verified (documentation blocked or absent from the READMEs).
- OpenTelemetry GenAI semantic conventions for agents: status not verified (opentelemetry.io blocked).
- LangSmith license and offering in 2026: nv.

---

## 7. Notable developments July–September 2026 (including the "decision model" category around Jev)

### Takeaway
The quarter was marked by:
- new Anthropic models (Sonnet 5, Opus 5, Fable 5.1) and the arrival of GPT-6 (Sol/Luna) in Codex;
- market consolidation (Cursor at SpaceX, Factory's funding rounds);
- a wave of **new harnesses from model vendors** (Grok Build, DeepSeek Harness, ZCode; MiMo Code in June) and **meta-harnesses** (qm; Omnigent in June);
- documentation and context tools for agents (OpenWiki, Graft);
- the emergence from stealth of **Jev (TypeSafe AI)**, the first "decision model": it produces typed decisions with a confidence score, instead of tokens. It is already plugged into Pydantic AI and into harness plugins.

### Cited Findings
- **Anthropic / Claude Code** [official docs, unless noted]:
  - **Claude Sonnet 5** (week of 2026-06-29 to 2026-07-03): default model for Pro, Team Standard and Enterprise seats; native 1M-token context.
  - **Claude Opus 5** (2026-07-20 to 2026-07-24): default Opus, 1M context, fast mode at $10 / $50 per MTok.
  - **Claude Fable 5.1** (2026-08-31 to 2026-09-04): 1M context.
  - July: built-in browser, artifacts that call MCP connectors, iOS simulator in beta, **Claude Security** plugin (multi-agent vulnerability scanning).
  - August: **cross-session messaging**, **self-hosted environments** (beta), **auto mode** by default on Aug 14, `/design`, `--restricted` for evaluation harnesses.
  - September: `/skill-doctor`, **`claude plugin eval`**, `maxEffortLevel`.
  - Main source: [What's new, weeks 27–37](https://code.claude.com/docs/en/whats-new).
  - "Projects" in beta (parallel threads, shared memory) and Opus 5.5 as default in v2.1.280: [Releasebot](https://releasebot.io/updates/anthropic/claude-code), [Havoptic](https://www.havoptic.com/tools/claude-code) [community, excerpt, unconfirmed].
- **OpenAI / Codex**:
  - rust-v0.156.0 (2026-09-22) and rust-v0.156.1 (2026-09-23): model picker "GPT-6 Sol or Luna"; full-screen TUI, `/usage`. — [releases](https://github.com/openai/codex/releases) [official docs]
  - GPT-5.5 behind Codex. — [NVIDIA blog](https://blogs.nvidia.com/blog/openai-codex-gpt-5-5-ai-agents/) [vendor blog, excerpt, date nv]
  - GPT-5.5 retirement announced for 2026-10-14. — [mean.ceo](https://blog.mean.ceo/codex-news-september-2026/) [community, excerpt, low reliability]
- **SpaceXAI**:
  - **Grok Build**: Rust harness under Apache-2.0, repository created on 2026-07-14. — [repo](https://github.com/xai-org/grok-build) [official docs]
  - Cursor acquisition closed on 2026-08-14 (see §1).
- **DeepSeek Harness (dsh)**: repository created on 2026-08-13; MIT, developer preview, Cordis plugin architecture. Immediate ecosystem: dsh-desktop, awesome-dsh-plugin, open-design ("Best DeepSeek Harness Design Plugin", 97.7k stars). — [repo](https://github.com/deepseek-ai/deepseek-harness); [open-design](https://github.com/nexu-io/open-design) [official docs]
- **ZCode** (Z.ai, 2026-09-20, Apache-2.0) — [repo](https://github.com/zai-org/ZCode). **MiMo Code** (Xiaomi, 2026-06-10, MIT) — [repo](https://github.com/XiaomiMiMo/MiMo-Code) [official docs]
- **qm** (YC, 2026-07-29), "multiplayer" harness in Slack and on the web. — [repo](https://github.com/yc-software/qm). **Omnigent** (2026-06-11), meta-harness. — [repo](https://github.com/omnigent-ai/omnigent) [official docs]
- **LangChain OpenWiki** (2026-06-22, MIT): "a CLI that writes and maintains agent documentation for your codebase". — [repo](https://github.com/langchain-ai/openwiki) [official docs]
- **Context and tooling for agents**:
  - Graft (2026-07-03), code graph for context. — [repo](https://github.com/trailhq/Graft)
  - Cloudflare `security-audit-skill` (2026-06-18). — [repo](https://github.com/cloudflare/security-audit-skill)
  - Google ARTEMIS (2026-08-13), Android automation integrated into Antigravity, Codex and Claude Code, "99%+ on AndroidWorld" (claim). — [repo](https://github.com/google/artemis)
  - opencodex (2026-06-18), proxy that plugs any LLM into Codex and Claude Code. — [repo](https://github.com/lidge-jun/opencodex)
  - autoharness (self-distilled skills). — [repo](https://github.com/tigerless-labs/autoharness)
  - All [official docs of the project].
- **Viral skill "ponytail"** (created on 2026-06-12, 144.6k stars): "think like the laziest senior dev… the best code is the code you never wrote" (YAGNI). Signal of the appetite for skills of **restraint** rather than generation. — [repo](https://github.com/DietrichGebert/ponytail) [community]
- **Methods**:
  - Spec Kit 1.0.8–1.0.10 (2026-09-17 to 2026-09-22): governance presets, workflow slots, DSH, Muse and Docker Agent integrations. — [releases](https://github.com/github/spec-kit/releases)
  - BMAD v6.10 (July 3: `bmad-loop`), v6.11 (Aug 10: 8 core skills), v6.12 (Sept 4: adaptive ceremony). — [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases)
  - GSD migrates to `open-gsd/gsd-core` (archived on 2026-06-26). — [repo](https://github.com/gsd-build/get-shit-done) [official docs]
- **Market**:
  - Factory raises $120M (2026-07, $4B) then $200M (2026-09, $5B). — [TFN](https://techfundingnews.com/factory-jumps-to-5b-in-5-months-with-200m-for-its-ai-droids/) [press, excerpt]
  - Cascade end of life (2026-07-01). — [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, excerpt]
- **"Decision model" category: Jev (TypeSafe AI)**. Brief list; the analysis is left to another researcher.
  - **What it is.** A **non-autoregressive** "System One" model: input = unstructured state; output = **probabilistic typed decisions with a confidence score**, described as "a smart if statement". Emerged from stealth on **2026-09-15** with a **$40M seed**. — [TypeSafe blog](https://typesafe.ai/blog/introducing-system-one-models-and-jev) [vendor blog, excerpt]; [MindStudio](https://www.mindstudio.ai/blog/jev-system-one-model-launch) [community, excerpt]
  - **Performance claims (vendor, inconsistent between sources)**: "up to 100× faster and 100× cheaper" according to TypeSafe; "193× faster, 445× cheaper" in the Tom's Hardware title; "194×" in another excerpt. "Can't hallucinate": marketing claim. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/typesafe-ais-jev-offers-an-alternative-to-llms-that-claims-to-be-193x-faster-and-445x-cheaper-system-one-type-model-is-bespoke-for-probabilistic-decision-making) [press, excerpt]
  - **Integrations already visible**:
    - Pydantic AI **`TypeSafeModel`** ("structured routing and argument filling", `typesafe_boolean_threshold`). — [releases](https://github.com/pydantic/pydantic-ai/releases) [official docs]
    - **browser-use/jev-ultrafast** (2026-09-16, "fastest and cheapest web agent", 18.6k stars). — [repo](https://github.com/browser-use/jev-ultrafast)
    - **fast-jev-compaction**, a Claude Code plugin that replaces the compaction summary with Jev decisions: each tool call is scored, obsolete items are removed or truncated, the rest is kept verbatim (2026-09-17). — [repo](https://github.com/tamaratran/fast-jev-compaction) [community]
    - LangChain post "Building a harness with Jev" (title only). — [LangChain](https://www.langchain.com/blog/building-a-harness-with-jev) [vendor blog, excerpt]
    - "Vercel's fastest adopted launch". — [Startup Fortune](https://startupfortune.com/typesafe-ais-decision-model-jev-becomes-vercels-fastest-adopted-launch/) [press, excerpt, low reliability]

### Inferences
- **Model vendors now publish their own open-source harness**: xAI/SpaceXAI, DeepSeek, Z.ai, Xiaomi, Moonshot, Mistral, Alibaba (Qwen). The harness is becoming a **model distribution channel**. For a multi-platform setup, it is better to target the common **standards** (ACP, MCP, Agent Skills, AGENTS.md) than each individual harness.
- Decision models like Jev target the harness's **micro-decisions**: routing, tool choice, compaction, stop or continue. They could reduce the cost of orchestration loops. The real effect remains to be evaluated (deferred to the "economics / routing" researcher).

### Gaps
- TypeSafe founders: an excerpt cites a "co-creator of ChatGPT and RLHF". Not verified, so not retained.
- Jev benchmarks and the baseline for comparing the "100× / 193× / 445×" figures: unknown (sources blocked).
- Other players in the "decision model" category: none found.
- No reliable coverage of JetBrains, Cursor 3.x or GitHub Universe 2026 (if it took place): search impossible (budget exhausted).
- Date Warp was open-sourced and announcement date of the Vibe Kanban phase-out: nv.

---

## 8. Implications for the POC / open questions

### Takeaway
For sentinel, the state of the art points to a POC structured in three layers. First, a **portable generic core**: Agent Skills + AGENTS.md + MCP, and Markdown artifacts for the spec, plan, tasks and state. Then **project-type specialization packs**, inspired by Spec Kit presets and bundles, BMAD modules, Agent OS profiles and Archon workflow packs. Finally, **adapters** to 2 to 3 harnesses. This POC would be instrumented with Claude Code's OTel and ccusage, and evaluated "with vs without pack" as `claude plugin eval` does.

### Cited Findings
- Evaluation against a no-plugin baseline: `claude plugin eval` (2026-09); `--restricted` for evaluation harnesses (2026-08). — [What's new](https://code.claude.com/docs/en/whats-new) [official docs]
- Cost attribution per skill and per agent via OTel (`skill.name`, `agent.name`, `query_source`). — [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) [official docs]
- Multi-host distribution through format conversion (Compound Engineering, 14 hosts) and local override (Archon). — [compound](https://github.com/EveryInc/compound-engineering-plugin); [Archon](https://github.com/coleam00/Archon) [official docs]
- Per-model skill optimization via an evaluator (GEPA `optimize_anything`). — [gepa](https://github.com/gepa-ai/gepa) [official docs]

### Inferences
- **POC harness choice.** Claude Code (reference: plugins, eval, OTel), Codex CLI (open source, GPT-6 family) and OpenCode (open source, multi-provider, base of Kilo). Add Copilot CLI if a pilot client is on GitHub Enterprise. Avoid any dependency on Gemini CLI on the consumer offering, on Roo and on Vibe Kanban.
- **Two ceremony paths to test** on agency project types: a "tiny" path (proposal → tasks → TDD implementation → review) and a "full" path (brief → PRD → architecture → epics → sprint), with an **explicit switching rule** inspired by BMAD v6.12's "Build determines the ceremony". To measure: cost, lead time, defects, human review effort.
- **Parallelism**: start with subagents + worktrees + cross-session messaging; introduce agent teams (experimental, linear cost) only for research and review, in line with the Anthropic docs.
- **Risk register**:
  - tool churn (Roo, Gemini CLI, Vibe Kanban, GSD, Windsurf/Cascade);
  - ToS of subscriptions in third-party harnesses (Anthropic blocks of January–March 2026);
  - non-OSI licenses (SUL-1.0, Commons Clause, FSL, ELv2) and AGPL;
  - Cursor's change of owner;
  - client confidentiality (prefer self-hosted environments, self-hosted OpenHands or controlled sandboxes).

### Gaps (open questions)
1. **Taxonomy**: which agency "project types" to keep (brochure site, e-commerce, mobile app, API/data, TMA application maintenance), and how to break them down along the domain × stack × governance × size-of-change axes?
2. **Marginal value of packs**: does a specialized pack beat the core alone, and by how much, at equal cost? No public data exists; this is the central measurement of the POC.
3. **Semantic portability**: does the same skill behave equivalently on Claude, GPT-6 and open-weight models? Are per-model variants needed (OmO approach) or automatic optimization (GEPA)?
4. **Project memory**: Markdown files (GSD, OpenSpec, Ralph) or a transactional graph (Beads/Dolt) for long, multi-contributor client projects?
5. **Meta-harness** (Omnigent, qm): should one be adopted or a minimal one built (Pi, Pydantic AI, Deep Agents), given their youth (June–July 2026)?
6. **Decision models** (Jev) for routing and compaction: real gain on a project loop? To be cross-checked with the "economics / routing" researcher.
7. **Multi-CLI measurement**: how to homogenize tokens and costs across Claude Code (OTel), Codex and OpenCode (logs and ccusage, LiteLLM estimates) without comparison bias?
8. **SDD criticisms to integrate** (Böckeler/Thoughtworks, Marmelab): to be retrieved, as they were not accessible during this research.
