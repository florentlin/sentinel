# A3 — Agnosticité d'un setup d'agents IA : standards, primitives, synchronisation, couche API (état au 2026-09-23)

> **Méthode et limites.** Le proxy réseau de la session bloquait la plupart des sites de doc officiels (developers.openai.com, opencode.ai, geminicli.com, agentskills.io, agents.md, agentclientprotocol.com, cursor.com, docs.github.com, linuxfoundation.org, zed.dev, arxiv.org). Contournement : lecture des **sources des docs dans les dépôts GitHub officiels** (clones du 2026-09-22/23 : `openai/codex`, `sst/opencode` branche `dev`, `google-gemini/gemini-cli`, `agentskills/agentskills`, `agentsmd/agents.md`, `agentclientprotocol/agent-client-protocol`, `github/docs`, `openai/openai-openapi`, etc.), des docs Anthropic (accessibles), du registre MCP et des métadonnées npm/PyPI. Pour Codex, la doc publique a migré sur developers.openai.com (bloqué) : les faits Codex viennent du **code source et du JSON Schema de config** (primaire, mais sans le texte explicatif). Le budget de recherche web a été épuisé en cours de route ; certains faits viennent donc uniquement de résumés de moteur de recherche et sont signalés comme tels.
> **Types de sources :** `[official docs]`, `[official spec]`, `[official source code]` (code/schéma publié par l'éditeur), `[registry data]` (npm/PyPI/registre MCP), `[vendor blog]`, `[foundation press]`, `[press]`, `[community]`, `[preprint]`.

---

## Q1 — Standards partagés : statut, gouvernance, adoption (AGENTS.md, Agent Skills, MCP, A2A, ACP, AG-UI, OTel GenAI) ; Claude Code et AGENTS.md

### Takeaway
En septembre 2026, trois couches sont standardisées de fait pour les agents de code : **AGENTS.md** pour les instructions (gouvernance AAIF / Linux Foundation), **Agent Skills (SKILL.md)** pour les capacités chargées à la demande (spec ouverte d'origine Anthropic, 46 clients listés, sans fondation) et **MCP** pour les outils (spec 2026-07-28, stateless). **ACP** s'est imposé entre éditeurs et agents. **A2A** et **AG-UI** concernent surtout les frameworks d'agents, pas les CLI de code. Les conventions **OTel GenAI** sont toujours au statut *Development*. **Claude Code lit AGENTS.md nativement depuis la v2.1.277 (2026-09-18)**, mais par défaut seulement en *fallback* (s'il n'y a aucun CLAUDE.md), et pas du tout sur Bedrock ou les autres providers tiers.

### Cited Findings

**AGENTS.md**
- L'**Agentic AI Foundation (AAIF)** a été créée par la Linux Foundation le **2025-12-09** avec trois projets fondateurs : MCP (Anthropic), goose (Block) et AGENTS.md (OpenAI). Membres Platinum : AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft, OpenAI. — [Linux Foundation, « LF Announces the Formation of the AAIF », 2025-12-09](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) `[foundation press]` (page bloquée : contenu connu seulement par des résumés de recherche).
- Le site agents.md affiche « stewarded by the Agentic AI Foundation » (Linux Foundation). Il annonce aussi un usage par « 60k open-source projects », un **chiffre promotionnel non vérifié**. — [agentsmd/agents.md, source du site, commit 2026-09-10](https://github.com/agentsmd/agents.md) `[official docs]`
- La liste de compatibilité du site compte **23 outils** : Codex, Amp, Jules, Cursor, Factory, RooCode, Aider, Gemini CLI, goose, Kilo Code, opencode, Phoenix, Zed, Semgrep, Warp, « Coding agent » (GitHub), VS Code, Ona, Devin, Windsurf, Autopilot & Coded Agents, Augment Code, Junie. **Claude Code n'y figure pas encore** (liste datée du 2026-09-10). — [agents.md, CompatibilitySection.tsx](https://github.com/agentsmd/agents.md/blob/main/components/CompatibilitySection.tsx) `[official docs]`
- La sémantique décrite par la FAQ du site est : « The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything. » — [agents.md, FAQSection.tsx](https://github.com/agentsmd/agents.md/blob/main/components/FAQSection.tsx) `[official docs]`. **Cette sémantique n'est pas universelle** : Claude Code et Codex concatènent les fichiers (voir Q2).
- **Claude Code et AGENTS.md** (doc officielle) :
  - À partir de la **v2.1.277**, Claude Code lit `AGENTS.md` (et `.claude/AGENTS.md`) du cwd et de ses ancêtres, à condition qu'il n'y ait **aucun** `CLAUDE.md`, `.claude/CLAUDE.md` ou `CLAUDE.local.md` sur ce chemin.
  - Le réglage **« Project instructions »** accepte quatre valeurs : `claude-md-or-agents-md` (défaut), `claude-md-and-agents-md`, `claude-md` et `managed-only`. On le règle via `/config` ou via `pluginConfigs["agents-md@builtin"].options.instructionFiles`. Ce réglage n'est pris en compte que dans les settings user, `--settings` ou managed ; il est **ignoré dans les settings project/local**.
  - Fichiers **non lus** : `AGENTS.local.md`, `AGENTS.override.md`, tout ce qui est sous `.agents/`.
  - Fonction **indisponible** : sur Bedrock et les autres providers tiers, ou si la télémétrie est désactivée (le « feature flag fetching » est requis) ; lors de la première session après une mise à jour ; si le plugin intégré `agents-md` est désactivé.
  - Le `CLAUDE.local.md` personnel **désactive la lecture d'AGENTS.md**.
  - Contournement recommandé : un `CLAUDE.md` contenant `@AGENTS.md`. Un symlink `CLAUDE.md → AGENTS.md` fonctionne, mais Edit/Write refusent d'écrire à travers un symlink, et Git sous Windows extrait le lien comme un fichier texte.
  - Source : [Anthropic, « How Claude remembers your project »](https://code.claude.com/docs/en/memory) `[official docs, consulté 2026-09-23]`
- Dans la presse, cette fonction est décrite comme un « AGENTS.md fallback » livré le 2026-09-18. DevOps.com parle d'un « built-in Claude Code Mod » ; **le terme « Mod » n'apparaît pas dans la doc officielle**, qui parle d'un « built-in `agents-md` plugin ». — [The Register, 2026-09-18](https://www.theregister.com/ai-and-ml/2026/09/18/anthropic-decides-to-support-openais-markdown-instructions-spec/5297588) `[press]` ; [DevOps.com](https://devops.com/claude-code-adds-agents-md-fallback-cutting-instruction-file-sprawl/) `[press]` (connus via résumés de recherche ; The Register bloqué).
- Dernière version de Claude Code : 2.1.280, publiée le 2026-09-22. — [npm @anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code) `[registry data]` ; [Claude Code changelog](https://code.claude.com/docs/en/changelog) `[official docs]`

**Agent Skills (SKILL.md)**
- Structure d'un skill : un dossier contenant `SKILL.md` (obligatoire) et, en option, `scripts/`, `references/`, `assets/`.
  - Frontmatter : `name` (≤ 64 caractères ; minuscules, chiffres, tirets), `description` (≤ 1024), `license`, `compatibility` (≤ 500), `metadata` (map string→string), `allowed-tools` (expérimental).
  - Chargement progressif (« progressive disclosure ») : métadonnées d'abord, puis le corps (< 5000 tokens recommandés), puis les ressources ; `SKILL.md` doit rester sous 500 lignes.
  - Source : [agentskills, specification.mdx, maj 2026-08-09](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) `[official spec]`
- Gouvernance : format « originally developed by Anthropic, released as an open standard », ouvert aux contributions. **Aucune fondation n'est mentionnée** (contrairement à AGENTS.md et MCP). — [agentskills README](https://github.com/agentskills/agentskills) `[official docs]`. Publication comme standard ouvert le 18/12/2025. — [Unite.AI](https://www.unite.ai/anthropic-opens-agent-skills-standard-continuing-its-pattern-of-building-industry-infrastructure/) `[press, via résumé de recherche]`
- **46 clients listés**, dont Claude Code, Claude, « ChatGPT & Codex », Gemini CLI, OpenCode, Cursor, GitHub Copilot, VS Code, Goose, Junie, Amp, Factory, OpenHands, Roo Code, Mistral Vibe, Kiro, TRAE, Spring AI, Databricks Genie Code, Snowflake Cortex Code, Tabnine et OpenClaw. — [agentskills, clients.jsx](https://github.com/agentskills/agentskills/blob/main/docs/snippets/clients.jsx) `[official docs]`
- **La spec n'impose pas d'emplacement.** Le guide d'implémentation décrit `.agents/skills/` (projet et `~`) comme « widely-adopted convention for cross-client skill sharing » ; certains clients scannent aussi `.claude/skills/`. — [agentskills, adding-skills-support.mdx](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx) `[official docs]`
- Claude Code suit la spec mais y ajoute des extensions : contrôle d'invocation, exécution en subagent, injection de contexte dynamique.
  - Hors de Claude Code (upload sur claude.ai, Skills API), seuls les **6 champs de la spec** sont acceptés. Un champ inconnu comme `argument-hint` provoque une **erreur bloquante**.
  - Tous les emplacements de skills documentés sont en `.claude/skills` (managed, `~/.claude`, projet, nested, `--add-dir`). **`.agents/skills` n'est pas mentionné.**
  - Source : [Anthropic, « Extend Claude with skills »](https://code.claude.com/docs/en/skills) `[official docs]`

**MCP (Model Context Protocol)**
- **Spec en vigueur : 2026-07-28** (release candidate du 2026-05-21). Principaux changements :
  - noyau **stateless** : fin de l'échange `initialize` et du header `Mcp-Session-Id` ; version, identité et capabilities passent dans `_meta` ;
  - headers `Mcp-Method` / `Mcp-Name`, qui permettent aux gateways de router et d'autoriser sans lire le corps ;
  - « Multi Round-Trip Requests » (`resultType: "input_required"`), qui remplacent les requêtes initiées par le serveur ;
  - listes cacheables (`ttlMs`, `cacheScope`) ;
  - durcissement de l'auth : validation de l'`iss` (RFC 9207), liaison au serveur d'auth émetteur, `application_type` dans le DCR ; **DCR déprécié au profit de CIMD** ;
  - **framework d'extensions** : Tasks, MCP Apps, Enterprise-Managed Authorization ;
  - **dépréciations** de Roots, Sampling, Logging et du transport HTTP+SSE, avec une fenêtre d'au moins 12 mois ;
  - SDK Tier 1 : TypeScript, Python, Go, C# ; Rust en beta.
  - Source : [MCP Blog, « The 2026-07-28 Specification »](https://blog.modelcontextprotocol.io/posts/2026-07-28/) `[official spec/blog]`
- Chronologie : spec 2025-11-25 (« anniversary release ») ; roadmap 2026 (2026-03-09) ; Den Delimarsky devient Lead Maintainer (2026-04-08) ; Enterprise-Managed Authorization stable (2026-06-18) ; spec 2026-07-28 ; nouvelle roadmap (2026-08-22). Le blog affirme que les SDK TS et Python dépassent « 1 billion total downloads » (**chiffre du projet**). — [MCP Blog, index](https://blog.modelcontextprotocol.io/posts/) `[vendor blog]`
- **Registre** : API publique en service (`/v0.1/servers`, alias `/v0`). Les entrées sont au format `server.json`, schéma **2025-12-11**, avec statut et `remotes` en `streamable-http`. — [MCP Registry API, requête du 2026-09-23](https://registry.modelcontextprotocol.io/v0.1/servers?limit=1) `[registry data]`
- **Adoption de la révision 2026-07-28 par les clients : inégale.**
  - Claude Code ne négocie la révision 2026-07-28 que sur le « v2 MCP client runtime » et avec `MCP_PROTOCOL_NEGOTIATION=auto` (**opt-in**). Il supporte CIMD ; SSE y est déprécié. — [Claude Code MCP](https://code.claude.com/docs/en/mcp), [env vars](https://code.claude.com/docs/en/env-vars) `[official docs]`
  - Gemini CLI 0.60.0 (2026-09-15) applique la RFC 9207 dans l'OAuth MCP. — [Gemini CLI changelog](https://github.com/google-gemini/gemini-cli/blob/main/docs/changelogs/latest.md) `[official docs]`
- **Contradiction de versions** : sur npm, la dernière version de `@modelcontextprotocol/sdk` est la 1.30.0 (2026-07-27), alors que la doc Claude Code cite un « MCP TypeScript SDK 2.0 » qui ajoute la révision 2026-07-28. Le SDK Python `mcp` est en 2.2.0 (2026-09-07). — [npm](https://www.npmjs.com/package/@modelcontextprotocol/sdk), [PyPI](https://pypi.org/project/mcp/) `[registry data]`. Le SDK TS v2 est probablement publié sous un autre tag ou nom (**non vérifié**).

**A2A (Agent2Agent)**
- Transféré par Google à la Linux Foundation en juin 2025. Le projet revendique plus de 150 organisations et des intégrations chez Google, Microsoft et AWS au bout d'un an (avril 2026). — [LF press, 2026-04-09](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) `[foundation press, via résumé]` ; [Google Open Source Blog, 2026-04](https://opensource.googleblog.com/2026/04/a-year-of-open-collaboration-celebrating-the-anniversary-of-a2a.html) `[vendor blog, via résumé]`. Chiffres **déclaratifs**.
- La **v1.0** a été publiée en 2026 (Agent Cards signées en JWS, multi-tenancy). La date du **12/03/2026** ne vient que de sources secondaires. — [bex.co, 2026-07-11](https://bex.co/blog/2026/07/11/a2a-v1-linux-foundation-deploy-agent-handshake) `[community, via résumé]`
- Dans les CLI de code, **seul Gemini CLI** utilise A2A nativement : des « remote subagents » définis en `.md` avec frontmatter. — [Gemini CLI, remote-agents.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/remote-agents.md) `[official docs]`. Aucune trace d'A2A dans les docs Claude Code, Codex ou OpenCode consultées (**absence de preuve**, pas preuve d'absence).

**ACP (Agent Client Protocol, lancé par Zed)**
- Version stable du protocole : **1**. Transport JSON-RPC sur stdio. Des schémas v1 et v2 sont publiés. — [ACP README](https://github.com/agentclientprotocol/agent-client-protocol) `[official docs]`
- Jalons, tous officiels :
  - co-lead maintainer Sergey Ignatov (JetBrains), 2026-02-18 ;
  - **registre stabilisé**, 2026-03-09 ;
  - Transports Working Group (WebSocket/HTTP pour agents distants, avec l'équipe Goose), 2026-04-22 ;
  - SDK Rust et TypeScript en 1.0, 2026-06-25 ;
  - **ACP v2 en Draft**, 2026-07-20.
  - Source : [ACP, docs/announcements](https://github.com/agentclientprotocol/agent-client-protocol/tree/main/docs/announcements) `[official docs]`. Dernière version npm de `@agentclientprotocol/sdk` : 1.5.0 (2026-09-21). — [npm](https://www.npmjs.com/package/@agentclientprotocol/sdk) `[registry data]`
- Registre co-lancé avec JetBrains le 2026-01-28 ; ACP était la fonction phare de Zed 1.0 (2026-04-29) ; plus de 50 agents enregistrés fin juin 2026. — [danilchenko.dev](https://www.danilchenko.dev/posts/agent-client-protocol/) `[community, via résumé]`
- Agents listés :
  - via adaptateur : Claude (« Zed's SDK adapter »), **Codex CLI** (« ACP's adapter ») ;
  - Cursor, Gemini CLI, **GitHub Copilot** (« public preview »), OpenCode, Goose, Junie, Kiro CLI, Mistral Vibe, Qwen Code, OpenHands, etc.
  - Source : [ACP, agents.mdx](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/docs/get-started/agents.mdx) `[official docs]`
- Support **natif** : `opencode acp` ([OpenCode, acp.mdx](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/acp.mdx)) et `gemini --acp` ([Gemini CLI, acp-mode.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/acp-mode.md)) `[official docs]`

**AG-UI**
- Protocole d'interaction agent ↔ interface, porté par CopilotKit. Il est événementiel (environ 16 types d'événements standard) et indépendant du transport (SSE, WebSockets, webhooks).
- Intégrations déclarées : LangGraph, CrewAI, Microsoft Agent Framework, Google ADK, AWS Strands, Mastra, Pydantic AI, Agno, LlamaIndex, AG2, **Claude Agent SDK**.
- Sources : [ag-ui README](https://github.com/ag-ui-protocol/ag-ui) `[official docs]`. `@ag-ui/core` **1.0.0** a été publié le 2026-09-17. — [npm](https://www.npmjs.com/package/@ag-ui/core) `[registry data]`
- Aucun support trouvé dans les CLI de code : AG-UI concerne les agents intégrés à des applications, pas les agents de dev.

**OpenTelemetry GenAI semantic conventions**
- Avec semconv **v1.42.0 (tag du 2026-06-12)**, tous les `gen_ai.*`, y compris les conventions MCP et OpenAI, **partent dans un dépôt dédié** (`open-telemetry/semantic-conventions-genai`) et sont dépréciés dans le dépôt principal. La dernière release du dépôt principal est la v1.44.0 (2026-08-04). — [semconv CHANGELOG](https://github.com/open-telemetry/semantic-conventions/blob/main/CHANGELOG.md) `[official docs]` (dates tirées des tags Git)
- Les conventions GenAI sont **très majoritairement au statut « Development »** : environ 2 000 badges Development contre environ 190 Stable, ces derniers correspondant surtout à des attributs généraux réutilisés. Dépôt actif au 2026-09-22. — [semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai) `[official docs]`
- Support par les outils :
  - Claude Code exporte en OTel (`claude_code.token.usage`, `claude_code.cost.usage`) avec quelques attributs `gen_ai.*` (`gen_ai.request.model`, `gen_ai.response.id`, `gen_ai.tool.call.id`…). — [Claude Code Monitoring](https://code.claude.com/docs/en/monitoring-usage) `[official docs]`
  - Codex a une section `[otel]` (`exporter`, `trace_exporter`, `metrics_exporter`, `log_user_prompt`). — [Codex config.schema.json](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json) `[official source code]`
  - Gemini CLI a un export OTLP natif. — [Gemini CLI telemetry.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/telemetry.md) `[official docs]`
  - L'OpenAI Agents SDK trace vers OpenAI par défaut et recommande de désactiver ce tracing sans clé OpenAI. — [openai-agents-python, docs/models](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]`

### Inferences
- Le socle portable est **AGENTS.md + SKILL.md + MCP**. ACP n'a d'intérêt que si la neutralité vis-à-vis de l'IDE compte. A2A et AG-UI sont hors périmètre d'un POC centré sur les agents de dev.
- Les standards fixent des **formats de fichiers, pas des sémantiques de chargement** : hiérarchie (concaténation ou « nearest wins »), emplacement des skills, priorités. La portabilité réelle se joue sur ces sémantiques.
- Pour une agence dont certains clients imposent Bedrock ou Vertex, le **support natif d'AGENTS.md par Claude Code n'est pas fiable**. L'import explicite `@AGENTS.md` reste la voie robuste.
- MCP 2026-07-28 est trop récent pour supposer un support homogène : les serveurs internes doivent rester compatibles avec l'ancienne révision.

### Gaps
- Nombre de membres de l'AAIF en 2026 : plus de 170 selon des résumés, **non vérifié** en source primaire (site de la LF bloqué).
- Contenu normatif et date exacte d'A2A v1.0 non vérifiés en source primaire.
- Statut « GA » du registre MCP et nombre de serveurs listés : non vérifiés.
- Aucune information sur un éventuel transfert d'Agent Skills à l'AAIF.
- Littérature académique : le preprint arXiv 2603.14805 (« Knowledge Activation: AI Skills as the Institutional Knowledge Primitive for Agentic Software Development ») a été identifié mais **pas lu** (arXiv bloqué). Aucune étude peer-reviewed sur la portabilité inter-agents n'a été trouvée.

---

## Q2 — Primitives par plateforme (Claude Code, Codex, OpenCode, Gemini CLI ; Cursor et Copilot en second rang)

### Takeaway
La forme converge : Markdown et frontmatter YAML, SKILL.md, MCP, hooks Pre/PostToolUse, modes headless en JSON. Les divergences qui restent sont celles qu'un modèle agnostique doit absorber par des adaptateurs :
- noms de fichiers et de répertoires ;
- **sémantique de hiérarchie** : concaténation (Claude Code, Codex, Gemini), « first match » (OpenCode) ou « nearest wins » (Copilot) ;
- **format des sous-agents** : TOML chez Codex, Markdown ailleurs ;
- **format des commandes** : TOML chez Gemini, Markdown ailleurs, fusion dans les skills chez Claude Code ;
- **mécanisme des hooks** : JSON/TOML + shell, ou plugins JS chez OpenCode, avec des noms d'événements différents ;
- modèles de permissions et de sandbox ;
- **choix de modèles** : Claude uniquement (Claude Code), Responses API uniquement (Codex), plus de 75 providers (OpenCode), Gemini (Gemini CLI).

### Cited Findings

Versions de référence : Claude Code **2.1.280** (2026-09-22) ; Codex CLI **0.156.1** (2026-09-23, tag `rust-v0.156.1`) ; OpenCode **1.18.32** (2026-09-21) ; Gemini CLI **0.60.0** (2026-09-15). — [npm @anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code), [npm @openai/codex](https://www.npmjs.com/package/@openai/codex), [npm opencode-ai](https://www.npmjs.com/package/opencode-ai), [npm @google/gemini-cli](https://www.npmjs.com/package/@google/gemini-cli) `[registry data]`

Liens abrégés du tableau (tous `[official docs]`, sauf Codex, qui est `[official source code]`) :
- **Claude Code** : [mem](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [sub](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks), [perm](https://code.claude.com/docs/en/permissions), [sbx](https://code.claude.com/docs/en/sandboxing), [mcp](https://code.claude.com/docs/en/mcp), [headless](https://code.claude.com/docs/en/headless), [sdk](https://code.claude.com/docs/en/agent-sdk/claude-code-features), [gw](https://code.claude.com/docs/en/llm-gateway), [gwp](https://code.claude.com/docs/en/llm-gateway-protocol).
- **Codex** : [schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json), [agents_md.rs](https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs), [hooks](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated), [docs/config.md](https://github.com/openai/codex/blob/main/docs/config.md), [skills](https://github.com/openai/codex/tree/main/codex-rs/ext/skills/src), [migration](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src), [sdk](https://github.com/openai/codex/blob/main/sdk/typescript/README.md).
- **OpenCode** : [rules](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/rules.mdx), [agents](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/agents.mdx), [commands](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/commands.mdx), [skills](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/skills.mdx), [plugins](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/plugins.mdx), [perm](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/permissions.mdx), [mcp](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/mcp-servers.mdx), [server](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/server.mdx), [sdk](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/sdk.mdx), [prov](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx), [config](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/config.mdx), [cli](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/cli.mdx).
- **Gemini CLI** : [gemini-md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md), [config](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md), [memport](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/memport.md), [skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [sub](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/subagents.md), [hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md), [cmds](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/custom-commands.md), [headless](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md), [routing](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/local-model-routing.md).

| Primitive | Claude Code 2.1.280 | Codex CLI 0.156.1 | OpenCode 1.18.32 | Gemini CLI 0.60.0 |
|---|---|---|---|---|
| **Fichier(s) d'instructions** ([mem]; [agents_md.rs]; [rules]; [gemini-md]) | `CLAUDE.md` : managed `/etc/claude-code/CLAUDE.md`, `~/.claude/CLAUDE.md`, `./CLAUDE.md` ou `./.claude/CLAUDE.md`, `CLAUDE.local.md`. `AGENTS.md` en fallback (v2.1.277+) | `AGENTS.md`, avec `AGENTS.override.md` prioritaire en local. `project_doc_fallback_filenames` pour d'autres noms (ex. `CLAUDE.md`). AGENTS.md utilisateur fourni par l'hôte (home) | `AGENTS.md` (projet, en remontant l'arborescence) et `~/.config/opencode/AGENTS.md`. Fallback `CLAUDE.md` / `~/.claude/CLAUDE.md`. `instructions: [...]` (globs, URL distantes) | `GEMINI.md` (`~/.gemini/GEMINI.md`, puis projet et ancêtres jusqu'à la racine de confiance, puis sous-dossiers). `context.fileName` configurable, ex. `["AGENTS.md","CONTEXT.md","GEMINI.md"]` |
| **Sémantique de hiérarchie** | Concaténation de la racine au cwd. Sous-dossiers chargés à la demande. `CLAUDE.local.md` lu après `CLAUDE.md` | Concatène tous les `AGENTS.md` de la racine du projet (marqueur `.git`, réglable par `project_root_markers`) jusqu'au cwd. Plafond `project_doc_max_bytes` = **32 768 octets** | « First matching file wins » dans chaque catégorie : `AGENTS.md` masque `CLAUDE.md` | Concaténation hiérarchique (`/memory show`, `/memory reload`) |
| **Imports / règles ciblées** ([mem]; [memport]) | `@path` (relatif au fichier, récursif, **4 niveaux max**). `.claude/rules/*.md` avec frontmatter `paths:` (globs), et `~/.claude/rules/` | Aucune syntaxe d'import trouvée dans le loader. `.codex/rules/*.rules` = règles *execpolicy* sur les commandes, pas des instructions | Via le tableau `instructions` de `opencode.json` | `@file.md` (memport, protection contre les cycles) |
| **Skills** ([skills] ×4) | `.claude/skills/<n>/SKILL.md`, `~/.claude/skills/`, managed, nested, plugins. Spec **plus extensions**. `.agents/skills` non documenté | `.agents/skills` (de la racine du repo au cwd), `~/.agents/skills`, `$CODEX_HOME/skills`, dossier admin/système, plugins. Métadonnées optionnelles `agents/openai.yaml`. Catalogue ≤ **2 % du contexte** (plafonné à 10k tokens) | `.opencode/skills`, `~/.config/opencode/skills`, `.claude/skills`, `~/.claude/skills`, `.agents/skills`, `~/.agents/skills`. Outil natif `skill`. Permissions par skill | `.gemini/skills` ou alias `.agents/skills` ; `~/.gemini/skills` ou `~/.agents/skills`. Skills d'extensions. Outil `activate_skill` |
| **Commandes custom** ([skills]; [migration]; [commands]; [cmds]) | **Fusionnées dans les skills**. `.claude/commands/*.md` toujours lus | Prompts custom **globaux uniquement** (selon [rulesync](https://github.com/dyoshikawa/rulesync) `[community]`). La migration Claude/Cursor convertit les commandes en **skills** | `.opencode/commands/*.md` et global. Frontmatter `description`, `agent`, `model`, `subtask`. `$ARGUMENTS` | **TOML** : `.gemini/commands/*.toml`, `~/.gemini/commands/`, namespacing par sous-dossier |
| **Sous-agents** ([sub]; [schema]; [agents]; [sub]) | Markdown + YAML dans `.claude/agents/` et `~/.claude/agents/` (`tools`, `model`, `omitClaudeMd`…). Plus agent teams et dynamic workflows | Multi-agent **activé par défaut** (`[agents]`). Rôles `[agents.<role>]` avec `description`, `config_file` (couche TOML), `nickname_candidates`. `default_subagent_model`, `max_depth`. Fichiers `.codex/agents/*.toml` (selon [ruler](https://github.com/intellectronica/ruler) `[community]`) | Agents primaires (Build, Plan) et subagents (General, Explore, Scout). Markdown dans `.opencode/agents/` et global, ou JSON. Invocation par `@mention` | Subagents intégrés (activés par défaut). Custom en Markdown dans `.gemini/agents/*.md` (`kind: local`). Distants via **A2A** |
| **Hooks** ([hooks]; [hooks]; [plugins]; [hooks]) | `hooks` dans `settings.json`. **33 événements**, dont SessionStart, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse(+Failure/Batch), Stop, SubagentStart/Stop, PreCompact/PostCompact, InstructionsLoaded, FileChanged, SessionEnd. Types : `command`, `http`, `prompt`, `agent`, `mcp_tool` | `[hooks]` en TOML (et `.codex/hooks.json` selon rulesync). **12 événements** : SessionStart/End, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse, Stop, SubagentStart/Stop, PreCompact/PostCompact, Interrupt. Schémas JSON d'E/S publiés. `allow_managed_hooks_only` | Pas de hooks déclaratifs : **plugins JS/TS** (ex. `tool.execute.before`), chargés depuis la config ou npm | **11 événements** aux **noms différents** : BeforeAgent/AfterAgent, BeforeModel/AfterModel, BeforeToolSelection, BeforeTool/AfterTool, PreCompress, SessionStart/End, Notification |
| **Permissions / sandbox** ([perm]; [sbx]; [schema]; [perm]) | Règles allow / ask / deny. Modes `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`. Bash sandboxé : Seatbelt (macOS), bubblewrap + socat (Linux/WSL2) | `sandbox_mode` : `read-only`, `workspace-write`, `danger-full-access`. `approval_policy` : `on-request`, `granular`, `never`. Profils `[permissions]`. *execpolicy*. Crates de sandbox Linux (bwrap) et Windows | `permission` allow / ask / deny par outil et par motif (ex. `"git *": "allow"`). Mode auto. `tools` déprécié depuis la v1.1.1 | Policy engine, trusted folders, sandbox (Seatbelt sur macOS, conteneurs) |
| **MCP** ([mcp] ×4) | `.mcp.json` (projet), `~/.claude.json`. stdio et HTTP streamable ; SSE déprécié. OAuth, dont CIMD. Révision 2026-07-28 en opt-in | `[mcp_servers]` : stdio (`command`) ou `url` avec `bearer_token_env_var`. OAuth (callback), `mcp_enterprise_managed_auth` | `mcp` local ou remote. OAuth automatique sur 401. Défauts d'organisation via `.well-known/opencode` | `mcpServers` dans `settings.json`. OAuth (RFC 9207 depuis la 0.60.0) |
| **Headless / SDK** ([headless]; [sdk]; [server]; [headless]) | `claude -p`, `--output-format` (json, stream-json). **Claude Agent SDK** (Python/TS) = moteur de Claude Code, qui charge CLAUDE.md, skills et hooks | Mode non interactif `codex exec` (doc `docs/exec.md`). SDK TS `@openai/codex-sdk` : lance le CLI et échange des événements JSONL (threads, sortie structurée). App-server JSON-RPC | `opencode run`. `opencode serve` : serveur HTTP, **OpenAPI 3.1**, port 4096. `@opencode-ai/sdk` | `gemini -p` ; `--output-format` json ou stream-json |
| **Modèles / providers** ([gw]; [gwp]; [schema]; [prov]; [routing]) | **Claude uniquement** : API Anthropic, Bedrock, Google Cloud Agent Platform (ex-Vertex), Microsoft Foundry, Claude Platform on AWS. Gateways aux formats Messages, Bedrock ou Vertex. Modèles non-Claude via une gateway : « not supported » | `model_providers` (`base_url` compatible OpenAI, `env_key`, auth **AWS SigV4**). **Wire API = `responses` uniquement.** OSS : Ollama, LM Studio (`oss_provider`) | AI SDK + Models.dev : « **75+ providers** », modèles locaux. Abonnements utilisables : ChatGPT Plus, GitHub Copilot, GitLab Duo | Gemini (API / Vertex). Gemma locale pour le routage seulement (expérimental) |
| **Config projet / globale** ([mem]; [schema]; [config]; [config]) | `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed ou server-managed. Plugins et marketplaces | `~/.codex/config.toml` (profils, confiance par `projects`) ; `.codex/config.toml` projet (selon ruler/rulesync) ; `requirements.toml` côté admin | Ordre de priorité : remote `.well-known/opencode`, puis `~/.config/opencode/opencode.json`, puis `OPENCODE_CONFIG`, puis `opencode.json` projet, puis `OPENCODE_CONFIG_CONTENT`, puis managed | `~/.gemini/settings.json`, `.gemini/settings.json`. Extensions |
| **ACP** | Via l'adaptateur de Zed | Via un adaptateur ACP | Natif (`opencode acp`) | Natif (`gemini --acp`) |
| **Import depuis d'autres agents** ([mem]; [migration]; [rules]; [config]) | `/import` (v2.1.213+) : AGENTS.md, serveurs MCP, commandes, subagents, skills. `/init` lit les règles Cursor et Copilot | `external-agent-migration` depuis Claude (« cla ») et Cursor (« cur ») : hooks de `settings.json`, MCP (`.mcp.json`, `.claude.json`), commandes → skills, subagents → TOML, import de la mémoire | Lit nativement `CLAUDE.md`, `~/.claude/CLAUDE.md`, `.claude/skills` (désactivable par `OPENCODE_DISABLE_CLAUDE_CODE*`) | `context.fileName` ; alias `.agents/skills` |

Plateformes secondaires :
- **GitHub Copilot** (doc officielle, commit du 2026-09-23) :
  - `AGENTS.md` peut être placé n'importe où ; « the **nearest** AGENTS.md file in the directory tree will take precedence ». À défaut, un seul `CLAUDE.md` ou `GEMINI.md` à la racine. S'y ajoutent `.github/copilot-instructions.md` et `.github/instructions/NAME.instructions.md`. — [github/docs, custom-instructions-agents.md](https://github.com/github/docs/blob/main/data/reusables/copilot/custom-instructions-agents.md) ; [add-repository-instructions.md](https://github.com/github/docs/blob/main/content/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions.md) `[official docs]`
  - Skills dans `.github/skills`, `.claude/skills` ou `.agents/skills`, et dans `~/.copilot/skills` ou `~/.agents/skills`. Installation via `gh skill`. Valable pour le cloud agent, la code review, le CLI et l'app. — [about-agent-skills.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`
  - Hooks dans `.github/hooks/*.json`. Événements en camelCase, dont `sessionStart`, `sessionEnd`, `userPromptSubmitted`, `preToolUse` (peut approuver ou refuser) et `postToolUse`. — [hooks.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/hooks.md) `[official docs]`
- **Cursor** (doc officielle inaccessible, cartographie **communautaire**) : `AGENTS.md`, `.cursor/rules/*.mdc`, `.cursor/mcp.json`, `.cursor/skills/`, `.cursor/agents/`, `.cursor/hooks.json`, `.cursor/cli.json` (permissions). — [ruler README](https://github.com/intellectronica/ruler), [rulesync file-formats](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) `[community]`
  - Cursor figure dans la liste des clients Agent Skills, dans la liste AGENTS.md et parmi les agents ACP (voir Q1). Continue a « rejoint Cursor » le 2026-06-18. — [rulesync supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md) `[community]`
- **Accès API direct** : aucune de ces primitives n'existe ; il faut les réimplémenter (voir Q4).
  - Le guide agentskills décrit comment ajouter le support des skills à n'importe quel agent : scan, catalogue, activation. — [adding-skills-support.mdx](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx) `[official docs]`
  - Anthropic expose aussi des skills via sa « Skills API » (6 champs de frontmatter validés). — [CC skills](https://code.claude.com/docs/en/skills) `[official docs]`

### Inferences
- **Trois points de friction structurels** pour un modèle « source unique + adaptateurs » :
  1. la **hiérarchie des instructions** : une même arborescence d'AGENTS.md imbriqués produit un contexte différent selon l'outil (concaténation, premier trouvé ou plus proche) ;
  2. les **hooks** : ni les noms, ni les charges JSON, ni les mécanismes (shell ou JS) ne correspondent ;
  3. les **sous-agents** : TOML chez Codex, et des champs de frontmatter propres à chaque outil.
- `.agents/skills/` est l'emplacement le plus partagé (Codex, OpenCode, Gemini CLI, Copilot). **Claude Code est l'exception** : il ne documente que `.claude/skills`.
- Codex n'accepte que la **Responses API** comme wire API. Un modèle non-OpenAI doit donc passer par un endpoint compatible Responses (Ollama, LM Studio, OpenRouter, proxy LiteLLM, fournisseur conforme Open Responses). Claude Code n'accepte officiellement que Claude.
- La **convergence est active et bidirectionnelle** : Claude Code importe depuis d'autres agents, Codex migre depuis Claude et Cursor, OpenCode et Copilot lisent `CLAUDE.md` et `.claude/skills`. La friction vient de la sémantique plus que de la syntaxe.

### Gaps
- Doc Codex officielle (developers.openai.com) non consultée : syntaxe exacte de `hooks.json`, emplacements documentés des rôles d'agents, statut de `~/.codex/prompts` et d'`AGENTS.md` global. Ces points ont été déduits du code et de sources communautaires.
- Doc Cursor officielle non consultée ; tout ce qui concerne Cursor est communautaire.
- Non vérifiés : présence d'une sandbox OS dans OpenCode, support OTel d'OpenCode, prise en charge des symlinks dans `.claude/skills` par Claude Code (la doc ne le confirme que pour `.claude/rules/`).
- Relation **Gemini CLI / « Google Antigravity CLI » (`agy`)** : rulesync v17 ne liste plus de cible Gemini CLI mais « Google Antigravity IDE/CLI », avec un ordre de découverte « Gemini-lineage » `AGENTS.md`, `CONTEXT.md`, `GEMINI.md`. Or le dépôt Gemini CLI reste actif (v0.60.0 du 2026-09-15) sans aucun avis de dépréciation. — [rulesync supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md) `[community]` ; [Gemini CLI changelog](https://github.com/google-gemini/gemini-cli/blob/main/docs/changelogs/latest.md) `[official docs]`. **À clarifier** (renommage, fusion ou coexistence).

---

## Q3 — Outils et pratiques de synchronisation (ruler, rulesync, imports, symlinks, migrations natives)

### Takeaway
Deux outils communautaires dominent. **rulesync** est très actif (v17.0.0 le 2026-09-21) et couvre environ 50 cibles et 9 familles de features, hooks et permissions compris. **ruler** (v0.3.44, 2026-06-30) est plus simple et centré sur les règles, MCP, skills et subagents. Les éditeurs internalisent la migration (`/import` Claude Code, `external-agent-migration` Codex, fallbacks OpenCode et Copilot), ce qui réduit le besoin d'outils tiers pour les instructions mais pas pour les hooks, les permissions et MCP. L'écosystème bouge vite, et la maintenance des adaptateurs a donc un coût réel.

### Cited Findings
- **ruler** (intellectronica) :
  - source unique : le dossier `.ruler/` (Markdown), avec chargement imbriqué ;
  - propagation des **serveurs MCP** (`.mcp.json`, `.codex/config.toml`, `opencode.json`, `.gemini/settings.json`…), des skills (`.claude/skills/`, `.agents/skills/` pour Codex, `.opencode/skills/`, `.gemini/skills/`…) et des subagents (`.claude/agents/`, `.codex/agents/*.toml`, `.cursor/agents/`, `.github/agents/`) ;
  - ajout automatique des fichiers générés au `.gitignore`.
  - Source : [ruler README, dernier commit 2026-08-19](https://github.com/intellectronica/ruler) `[community]`. npm 0.3.44 (2026-06-30), créé le 2025-05-21. — [npm @intellectronica/ruler](https://www.npmjs.com/package/@intellectronica/ruler) `[registry data]`
- **rulesync** (dyoshikawa) :
  - source unique : `.rulesync/**` ;
  - commandes : `rulesync generate --targets "*" --features "*"`, `import` (depuis CLAUDE.md, `.cursorrules`, copilot-instructions) et `convert --from cursor --to copilot,claudecode` ;
  - features : rules, ignore (déprécié au profit de permissions), mcp, commands, subagents, skills, hooks, permissions, checks ;
  - cibles « open standard » **AGENTS.md** et **AgentsSkills** ;
  - génération **« simulated »** de commandes, subagents et skills pour les outils qui ne les ont pas nativement (ex. Codex, Cursor) ;
  - **hooks canoniques en camelCase**, traduits en PascalCase pour Claude Code, Codex, Goose, Qwen, et **émis en plugin JS pour OpenCode** (`.opencode/plugins/rulesync-hooks.js`).
  - Sources : [rulesync README](https://github.com/dyoshikawa/rulesync), [supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md), [file-formats](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) `[community]`. v17.0.0 le 2026-09-21, paquet créé le 2025-06-18 : **17 versions majeures en ~15 mois**. — [npm rulesync](https://www.npmjs.com/package/rulesync) `[registry data]`
- **Signaux d'instabilité de l'écosystème** (source unique, communautaire) :
  - Roo Code est en fin de vie (dernière version v3.54.0 le 2026-05-15, dépôt archivé ; suite communautaire « Zoo Code ») ;
  - Continue a rejoint Cursor le 2026-06-18 (v2.0.0 finale) ;
  - Tabnine CLI est passé en « Legacy » le 2026-09-15, et le nouveau CLI Tabnine est une **distribution d'OpenCode** ;
  - Kiro IDE et Kiro CLI ont des formats de subagents divergents ;
  - Antigravity 2.0 est scindé en IDE et CLI.
  - Source : [rulesync README, « Target and deprecation notes »](https://github.com/dyoshikawa/rulesync) `[community]`
- **Mécanismes natifs** :
  - Claude Code recommande `@AGENTS.md` dans `CLAUDE.md` plutôt qu'un symlink (écriture refusée à travers le lien, problèmes Windows). Les symlinks sont acceptés dans `.claude/rules/` (une cible externe demande une approbation). — [CC memory](https://code.claude.com/docs/en/memory) `[official docs]`
  - Claude Code `/init` lit `.cursor/rules/`, `.cursorrules` et `.github/copilot-instructions.md` ; avec `CLAUDE_CODE_NEW_INIT=1`, il lit aussi `AGENTS.md`, `.devin/rules/`, `.windsurf/rules/` et `.clinerules`. `/import` (v2.1.213+) fait une copie ponctuelle de la config d'un autre agent. — même source
  - Codex `external-agent-migration` : voir Q2. — [Codex source](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src) `[official source code]`
  - OpenCode accepte `instructions` (globs comme `.cursor/rules/*.md`, ou URL distantes, ex. `raw.githubusercontent.com`) et lit `CLAUDE.md` et `.claude/skills` en fallback. — [OpenCode rules](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/rules.mdx) `[official docs]`
  - Gemini CLI permet de configurer `context.fileName`. — [Gemini gemini-md.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md) `[official docs]`
  - Copilot accepte `CLAUDE.md`/`GEMINI.md` comme alternatives et lit `.claude/skills`. — [github/docs](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`
- **Distribution de skills** : `gh skill` (GitHub CLI) installe des skills depuis des dépôts GitHub. — [about-agent-skills.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`

### Inferences
- **Pour les instructions**, l'outillage tiers devient superflu : un `AGENTS.md` canonique plus un `CLAUDE.md` d'une ligne (`@AGENTS.md`) couvre Codex, OpenCode, Copilot, Cursor, Claude Code et Gemini (ce dernier avec `context.fileName`).
- **Pour les skills**, `.agents/skills/` couvre tout sauf Claude Code. Il faut un adaptateur (copie ou lien vers `.claude/skills/`) et tenir les skills « core » à la spec stricte.
- **Pour MCP, les hooks, les permissions et les sous-agents**, un générateur reste nécessaire. rulesync est le plus complet, mais la cadence de ses versions majeures impose d'**épingler une version** et de tester les sorties en CI.
- La génération « simulated » de rulesync est une forme de **dégradation gracieuse** : une fonction absente devient une instruction dans le fichier de règles.

### Gaps
- Nombre d'étoiles GitHub, téléchargements npm et adoption réelle de ruler et rulesync : **non obtenus** (API GitHub et api.npmjs.org bloquées).
- Autres outils (CLI `skills` de Vercel, openskills, `agent-rules`, etc.) : **non vérifiés** (budget de recherche épuisé).
- Aucune étude indépendante sur la fidélité des conversions (ex. hooks traduits).

---

## Q4 — Couche API directe : SDK multi-providers, gateways, différences d'API

### Takeaway
Les deux API de référence convergent sur plusieurs points : niveaux d'effort `low` à `max`, cache à **breakpoints explicites** (OpenAI les a ajoutés), sorties structurées strictes. Elles restent incompatibles sur trois axes : **état** (Responses est stateful, avec reasoning chiffré et `previous_response_id`), **format des tool calls** (blocs `tool_use`/`tool_result` contre items `function_call`/`function_call_output`) et **sémantique du cache** (TTL, prix, rétention). Les couches d'abstraction (LiteLLM, AI SDK, Pydantic AI, OpenAI Agents SDK avec adaptateurs, Open Responses) couvrent le cœur mais **dégradent les fonctions avancées**, et les éditeurs le documentent eux-mêmes (compat « not production-ready », adaptateurs « best-effort, beta »).

### Cited Findings

| Dimension | Anthropic Messages | OpenAI Responses | Sources |
|---|---|---|---|
| **Effort / raisonnement** | `output_config.effort` : `low`, `medium`, `high`, `xhigh`, `max` (selon le modèle). Défaut `high`, sauf Claude Opus 5.5 (`medium`). `xhigh` est recommandé pour le code et l'agentique. Thinking « adaptive ». `thinking.budget_tokens` est **déprécié sur 4.6 et rejeté (400) à partir de 4.7** | `reasoning.effort` : `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` (« Not all reasoning models support every value »). `reasoning.encrypted_content` pour le mode stateless | [Anthropic, Effort](https://platform.claude.com/docs/en/build-with-claude/effort) ; [Extended thinking (legacy)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) `[official docs]` ; [openai/openai-openapi, commit 2026-09-22](https://github.com/openai/openai-openapi) `[official spec]` |
| **État conversationnel** | Le client renvoie l'historique ; les résultats d'outils reviennent dans le tour suivant (`tool_result` + `tool_use_id`) | `previous_response_id`, Conversations API, `store`. Des features « Responses-only » (reasoning `mode`/`context`, tool search, WebSocket) sont rejetées sur Chat Completions et sur les backends non-Responses | [Anthropic, Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) `[official docs]` ; [openai-openapi](https://github.com/openai/openai-openapi) ; [Agents SDK, models](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]` |
| **Prompt caching** | `cache_control` automatique (au niveau de la requête) ou breakpoints explicites par bloc. TTL **5 min** (écriture ×1,25) ou **1 h** (écriture ×2). Lecture ×0,1 | Cache implicite par défaut plus **`prompt_cache_breakpoint: {mode: "explicit"}`**. `prompt_cache_options` : `ttl` minimal (`30m`, seule valeur), `mode` `implicit` (1 breakpoint implicite + jusqu'à 3 explicites) ou `explicit` (jusqu'à 4). `prompt_cache_key`. `prompt_cache_retention` (`in_memory`/`24h`) **déprécié** ; rétention **24 h par défaut** pour les organisations sans ZDR, et **24 h seulement** pour `gpt-5.5` et suivants | [Anthropic, Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) `[official docs]` ; [openai-openapi](https://github.com/openai/openai-openapi) `[official spec]` |
| **Format des tool calls** | Blocs de contenu `tool_use` (`id`, `name`, `input` en objet) et `tool_result` (`tool_use_id`). `strict: true` sur les outils | Items `function_call` (`call_id`, `name`, `arguments` en **chaîne JSON**, `namespace`…) et `function_call_output` | [Anthropic, Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) ; [openai-openapi](https://github.com/openai/openai-openapi) |
| **Sorties structurées** | `output_config.format` (JSON Schema) et strict tool use, **GA** sur l'API Claude, AWS, Google Cloud et Foundry | `json_schema` + `strict` dans le spec | [Anthropic, Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) `[official docs]` ; [openai-openapi](https://github.com/openai/openai-openapi) |
| **Compatibilité croisée native** | Couche « OpenAI SDK compatibility » : « **not considered a long-term or production-ready solution** ». `strict` ignoré, **pas de prompt caching**, champs non supportés **ignorés silencieusement** | Open Responses : spec ouverte « inspired by the OpenAI Responses API » (OpenAPI datée et tests de conformité) | [Anthropic, OpenAI SDK compat](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) `[official docs]` ; [openresponses/openresponses, commit 2026-07-15](https://github.com/openresponses/openresponses) `[official spec]` |

SDK et gateways (versions relevées le 2026-09-23) :
- **LiteLLM** 1.102.1 ([PyPI](https://pypi.org/project/litellm/) `[registry data]`) :
  - SDK et proxy ; endpoint Anthropic `/v1/messages` unifié ;
  - guides « Claude Code with Non-Anthropic Models » (2026-01-16) et « Claude Code with MCPs ». — [LiteLLM cookbook, ai_coding_tool_guides](https://github.com/BerriAI/litellm/blob/main/cookbook/ai_coding_tool_guides/index.json) `[vendor docs]`
  - **Contradiction** : Anthropic « doesn't support routing Claude Code to non-Claude models through any gateway ». — [CC llm-gateway](https://code.claude.com/docs/en/llm-gateway) `[official docs]`. Techniquement faisable, officiellement non supporté.
- **Gateways pour Claude Code** : doivent exposer le format Anthropic Messages (`/v1/messages`), Bedrock InvokeModel ou Google Cloud rawPredict, et transmettre tels quels `anthropic-beta` et `anthropic-version` ; « a gateway that doesn't forward [new capabilities] breaks the corresponding features ». — [CC gateway protocol](https://code.claude.com/docs/en/llm-gateway-protocol) `[official docs]`
- **OpenRouter** (via la doc de Pydantic AI) :
  - sa Responses API utilise les mêmes champs de TTL et d'usage qu'OpenAI ;
  - « provider sticky routing » pour la localité du cache ;
  - paramètre `openrouter_reasoning` ;
  - Pydantic AI **ne traduit pas** son `CachePoint` en breakpoints OpenAI via OpenRouter ;
  - `tool_choice` forcé incompatible avec le thinking des modèles `anthropic/` routés.
  - Source : [pydantic-ai, docs/models/openrouter.md](https://github.com/pydantic/pydantic-ai/blob/main/docs/models/openrouter.md) `[official docs]`
- **Pydantic AI** 2.48.0 ([PyPI](https://pypi.org/project/pydantic-ai/)) : pages de providers pour anthropic, bedrock, cerebras, cohere, google, groq, huggingface, mistral, ollama, openai, **openai-codex**, openrouter, snowflake, xai, zai, **github-copilot**. — [docs/models](https://github.com/pydantic/pydantic-ai/tree/main/docs/models) `[official docs]`. Pydantic AI est aussi intégré à AG-UI et apparaît parmi les clients ACP (voir Q1).
- **OpenAI Agents SDK** 0.22.3 ([PyPI](https://pypi.org/project/openai-agents/)) :
  - `OpenAIResponsesModel` recommandé ;
  - modèles non-OpenAI via un endpoint compatible (en **Chat Completions** « because many LLM providers still do not support the Responses API »), ou via les adaptateurs **LiteLLM** et **Any-LLM** « best-effort, beta basis » ;
  - usage parfois non remonté, sorties structurées et tool calling à valider par backend.
  - Source : [docs/models/index.md](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]`. `any-llm-sdk` 1.28.0. — [PyPI](https://pypi.org/project/any-llm-sdk/) `[registry data]`
- **Vercel AI SDK** (`ai` 7.0.112, [npm](https://www.npmjs.com/package/ai)) : c'est la couche provider d'OpenCode, avec Models.dev. — [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) `[official docs]`
- **SDK liés à un agent** : Claude Agent SDK en TS 0.3.280 et Python 0.2.158 (Claude uniquement, mêmes providers que Claude Code) ; Codex SDK TS 0.156.1 (lance le CLI Codex, donc Responses uniquement) ; `@opencode-ai/sdk` 1.18.32 (client HTTP du serveur OpenCode, donc multi-providers par construction). — [npm](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk), [PyPI](https://pypi.org/project/claude-agent-sdk/), [Codex SDK README](https://github.com/openai/codex/blob/main/sdk/typescript/README.md), [OpenCode sdk.mdx](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/sdk.mdx) `[registry data / official docs]`
- **Abonnements et harness tiers** : OpenCode indique que des plugins permettent d'utiliser Claude Pro/Max et qu'« **Anthropic explicitly prohibits this** » ; ces plugins ne sont plus inclus depuis OpenCode 1.3.0. En revanche, ChatGPT Plus, GitHub Copilot et GitLab Duo sont utilisables « with zero setup ». — [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) `[official docs, point de vue OpenCode]`
  - **Incohérence interne** : la même page décrit encore l'option « Claude Pro/Max » de `/connect`.
  - Position officielle d'Anthropic **non consultée**.

### Inferences
- **Mapping d'effort** : sur `low` à `max`, un mapping 1:1 est plausible entre OpenAI et Anthropic, mais `none` et `minimal` n'ont pas d'équivalent Anthropic et les valeurs par défaut diffèrent (`high` contre `medium` selon le modèle). Il faut une table de correspondance explicite par modèle.
- **Caching** : les deux API ont désormais des breakpoints explicites (4 maximum), ce qui rend une abstraction « cache point » réaliste. Mais les TTL (5 min / 1 h contre 30 min minimum), les prix et la **rétention par défaut de 24 h chez OpenAI** diffèrent. Ce dernier point touche la **confidentialité des données clients** d'une agence (vérifier le ZDR).
- **Reasoning** : l'état chiffré d'OpenAI (`encrypted_content`, `previous_response_id`) et les blocs de thinking d'Anthropic ne sont **pas transférables** d'un provider à l'autre. Changer de modèle en cours de conversation fait perdre le raisonnement, et Claude Code documente qu'un changement de modèle entraîne un tour sans cache ([CC, prompt caching](https://code.claude.com/docs/en/prompt-caching) `[official docs]`).
- **Architecture recommandée** pour l'accès direct : une couche d'abstraction (Pydantic AI ou AI SDK) pour 80 % des cas, et le SDK natif pour les fonctions avancées (breakpoints, effort `max`, sorties structurées strictes). Utiliser une gateway (LiteLLM) pour la gouvernance (clés, budgets, logs), pas pour « déguiser » un modèle en un autre.

### Gaps
- Les paramètres de l'API Gemini (thinking level ou budget, caching implicite ou explicite) et sa couche de compatibilité OpenAI n'ont pas été consultés.
- Prix du cache OpenAI (remise sur la lecture) : non vérifiés (docs OpenAI bloquées).
- Soutiens et adoption d'Open Responses : non vérifiés.
- Doc officielle d'OpenRouter : non consultée (seulement via Pydantic AI).

---

## Q5 — Ce qui n'est pas portable, et stratégies de dégradation gracieuse

### Takeaway
Ce qui n'est pas portable se concentre dans quatre zones : (a) les extensions propriétaires des primitives communes (frontmatter de skills propre à Claude, hooks riches, règles conditionnelles) ; (b) les fonctions d'orchestration propres à un outil (agent teams, workflows, plugins et marketplaces, serveur HTTP d'OpenCode, A2A de Gemini) ; (c) la couche modèle (reasoning, cache, auth par abonnement) ; (d) les conditions d'exécution (lecture d'AGENTS.md coupée sur les providers tiers, révision MCP en opt-in). La stratégie est de viser un **plus petit dénominateur commun explicite** et d'ajouter des **surcouches optionnelles par outil**, générées et testées.

### Cited Findings

| Élément non portable | Où | Pourquoi | Dégradation proposée | Sources |
|---|---|---|---|---|
| Extensions de frontmatter des skills (`argument-hint`, invocation, `context` fork, injection dynamique) | Claude Code | Hors des 6 champs de la spec ; erreur bloquante sur claude.ai et la Skills API | Skills « core » strictement conformes à la spec dans `.agents/skills` ; variantes Claude seulement dans `.claude/skills` | [CC skills](https://code.claude.com/docs/en/skills) ; [spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) |
| Règles conditionnelles (`paths:` dans `.claude/rules`, `.github/instructions/*.instructions.md` par chemin chez Copilot, `.mdc` Cursor) | CC, Copilot, Cursor | Pas d'équivalent chez Codex ou Gemini ; les `instructions` d'OpenCode ne sont pas conditionnelles | Des `AGENTS.md` imbriqués par dossier (lus par CC, Codex, Copilot, OpenCode) ; générer les formats conditionnels en plus | [CC memory](https://code.claude.com/docs/en/memory) ; [Copilot](https://github.com/github/docs/blob/main/content/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions.md) ; [rulesync](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) |
| Hooks riches (33 événements ; types `http`, `prompt`, `agent`, `mcp_tool`) | Claude Code | Codex a 12 événements aux noms proches, Gemini 11 aux noms différents, Copilot utilise le camelCase, OpenCode des plugins JS | Noyau commun : SessionStart, UserPromptSubmit, Pre/PostToolUse, Stop. Scripts autonomes qui lisent le JSON sur stdin, avec un adaptateur de payload par outil. **Contrôles critiques assurés par la sandbox et les permissions, pas par les hooks seuls** | [CC hooks](https://code.claude.com/docs/en/hooks) ; [Codex hooks](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated) ; [Gemini hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md) ; [Copilot hooks](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/hooks.md) |
| Hooks au niveau du modèle (BeforeModel/AfterModel, BeforeToolSelection) | Gemini CLI | Aucun équivalent ailleurs | Déporter ces politiques dans une gateway LLM | [Gemini hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md) |
| Sous-agents en TOML ; `AGENTS.override.md` ; *execpolicy* ; profils de permissions | Codex | Formats propres à Codex | Définir les sous-agents en Markdown de façon canonique et générer le TOML (la migration de Codex le fait déjà) | [Codex schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json) ; [migration](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src) |
| Commandes en TOML ; extensions ; sous-agents A2A distants | Gemini CLI | Formats et protocole propres | Préférer les skills aux commandes (convergence) ; générer le TOML | [Gemini cmds](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/custom-commands.md) |
| Plugins et marketplaces, output styles, agent teams, dynamic workflows, routines, channels, `/goal`, auto memory | Claude Code | Propriétaires | À traiter comme des « accélérateurs » optionnels, hors du socle | [CC docs index](https://code.claude.com/docs/llms.txt) |
| Config distante `.well-known/opencode`, serveur HTTP OpenAPI, plugins JS | OpenCode | Propriétaires | Idem | [OpenCode config](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/config.mdx) |
| Lecture d'AGENTS.md sur Bedrock ou providers tiers, ou télémétrie coupée ; `CLAUDE.local.md` qui masque AGENTS.md | Claude Code | Dépend des feature flags et de la priorité des fichiers | `CLAUDE.md` avec `@AGENTS.md` (robuste dans tous les cas) | [CC memory](https://code.claude.com/docs/en/memory) ; [feature availability](https://code.claude.com/docs/en/feature-availability) |
| Modèles non-Claude dans Claude Code ; modèles non-Responses dans Codex | CC, Codex | Choix des éditeurs | Réserver le multi-modèle à OpenCode ou à l'API directe ; pour Codex, passer par un endpoint compatible Responses | [CC gateway](https://code.claude.com/docs/en/llm-gateway) ; [Codex schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json) |
| Auth par abonnement (Claude Pro/Max) dans un harness tiers | Anthropic | Interdit selon OpenCode | Clés API ou gateway d'entreprise | [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) |
| Révision MCP 2026-07-28 (stateless, CIMD, extensions) | Tous | Support client inégal (opt-in dans CC) | Serveurs rétro-compatibles ; privilégier les serveurs HTTP distants avec OAuth, portables entre clients | [MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) ; [CC env vars](https://code.claude.com/docs/en/env-vars) |

### Inferences
- **Principe** : le socle portable (AGENTS.md, skills conformes à la spec, liste MCP canonique) doit rester **fonctionnellement suffisant** à lui seul. Les surcouches par outil ne doivent qu'améliorer l'ergonomie, jamais porter une règle de sécurité ou de conformité.
- **Dégradation par « simulation »** : une capacité absente chez un outil (commande, subagent) peut être réécrite en instruction textuelle (approche rulesync). La perte de fiabilité qui en résulte est à mesurer dans le POC.
- **Sécurité** : les hooks divergent trop pour servir de garde-fou universel. Les garanties doivent venir de la sandbox et des permissions natives de chaque outil (configurées une à une) et/ou d'une gateway.

### Gaps
- Aucune mesure publiée de la perte de qualité quand on passe d'une primitive native à sa version « simulée », ni de l'effet des différences de hiérarchie sur le comportement des agents.

---

## Implications pour le POC / questions ouvertes

**Proposition d'architecture (source unique + adaptateurs minces), à tester :**
1. `AGENTS.md` canonique à la racine (et imbriqué au besoin), en Markdown pur, **sans syntaxe d'import** (Codex n'en a pas), sous 32 KiB cumulés (plafond de Codex). À côté, `CLAUDE.md` = `@AGENTS.md` plus le spécifique Claude, ce qui reste robuste sur Bedrock/Vertex et avec un `CLAUDE.local.md`. Pour Gemini, `context.fileName: ["AGENTS.md","GEMINI.md"]`.
2. `.agents/skills/` en **spec stricte** (6 champs), lu nativement par Codex, OpenCode, Gemini et Copilot, avec un adaptateur `.claude/skills/` (copie ou symlink, à valider).
3. Liste MCP canonique (YAML) générée vers `.mcp.json`, `.codex/config.toml`, `opencode.json` et `.gemini/settings.json`. Préférer les serveurs HTTP distants avec OAuth et épingler les révisions.
4. Hooks canoniques : quelques événements communs, scripts autonomes, un adaptateur par outil. Garde-fous dans la sandbox et les permissions natives.
5. Sous-agents en Markdown canonique, générés en TOML pour Codex.
6. Table modèle × effort par plateforme ; pour l'API directe, une abstraction (Pydantic AI ou AI SDK) avec échappatoire vers les SDK natifs.
7. Générateur : **rulesync épinglé** ou script maison. Faire un contrôle de dérive en CI (fichiers générés versionnés ou vérifiés).

**Mesures possibles pour le POC :**
- parité du contexte effectivement chargé par outil (`/context`, `/memory`, `/memory show`) ;
- taux de déclenchement des skills ;
- coût en tokens et taux de cache hit ;
- parité des hooks, testée par des scénarios « commande interdite » ;
- temps d'onboarding d'un nouveau projet client.

**Questions ouvertes :**
- Effet réel des sémantiques de hiérarchie (concaténation, premier trouvé, plus proche) sur le comportement avec des AGENTS.md imbriqués.
- Claude Code suit-il les symlinks dans `.claude/skills` ?
- Statut Gemini CLI / Antigravity CLI.
- Coût de maintenance face à la cadence de l'écosystème (17 versions majeures de rulesync en ~15 mois, sorties de marché de Roo Code et de Continue).
- Confidentialité : rétention de cache de 24 h par défaut chez OpenAI hors ZDR ; CGU des abonnements dans les harness tiers.
- Mapping OTel quand les conventions GenAI sont encore au statut *Development* et ont changé de dépôt en juin 2026 (semconv v1.42.0).
