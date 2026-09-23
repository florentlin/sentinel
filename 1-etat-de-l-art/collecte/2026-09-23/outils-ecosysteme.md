# Écosystème des agents de code, harnesses, méthodes et outils de support (état au 2026-09-23) : catalogue et analyse « noyau générique + spécialisation par type de projet »

Collecte du 2026-09-23 pour « sentinel ». Le périmètre couvre le catalogue et la comparaison des outils. La coordination, la portabilité, l'économie des tokens (Jev en détail) et l'évaluation sont traitées par d'autres chercheurs.

**Légende des types de source** :
- `[official docs]` : dépôt, documentation, release notes ou changelog officiels ;
- `[vendor blog]` : communication d'éditeur, chiffres auto-déclarés ;
- `[presse]` : média ;
- `[community]` : blog, issue ou agrégateur de praticien ;
- `[preprint]`, `[peer-reviewed]`, `[benchmark]`.

**Conventions de lecture** :
- **[extrait]** : information lue dans l'extrait renvoyé par le moteur de recherche. La page n'a pas été ouverte, car le proxy réseau la bloquait. Le niveau de confiance est donc réduit.
- **nv** : non vérifié dans cette collecte.
- Stars, licences et statut d'archivage GitHub ont été relevés le 2026-09-23 via l'API de recherche GitHub. La licence correspond au champ SPDX de GitHub, confirmé par des requêtes `license:`.
- Les stars mesurent la popularité, pas la qualité.
- Sur une page Releases GitHub, les dates de l'année en cours s'affichent sans année. Une release « Sep 22 » sans année est donc lue comme **2026**, ce qui est cohérent avec les numéros de version.

**Limites de la collecte** :
- Le budget WebSearch de la session a été épuisé en cours de collecte.
- Le proxy a bloqué, entre autres : cursor.com, devin.ai, kiro.dev, windsurf.com, developers.openai.com, docs.github.com, github.blog, martinfowler.com, arxiv.org, wikipedia.org, typesafe.ai, theregister.com, finance.yahoo.com, langchain.com et docs.bmad-method.org.
- Les sources primaires consultées directement sont donc surtout **les dépôts GitHub** (README, releases, issues, code) et **code.claude.com / claude.com**.
- Pour les produits fermés (Cursor, Devin, Kiro, Jules, Amp, Factory, Copilot), plusieurs faits reposent sur des extraits.

---

## 1. Agents de code et environnements : statut en 2026-09, et lesquels comptent pour un setup multi-plateforme

### Takeaway
Le paysage a fortement changé depuis mi-2026 :
- Cursor a été racheté par SpaceX (clôture le 14/08/2026).
- Gemini CLI n'est plus servi aux comptes grand public depuis le 18/06/2026. Il est remplacé par l'Antigravity CLI, propriétaire.
- Roo Code a fermé (archivé le 15/05/2026).
- Windsurf est devenu Devin Desktop (02/06/2026).
- Le client Warp est passé en open source.
- Anthropic a bloqué à plusieurs reprises l'usage des abonnements Claude dans des harnesses tiers (janvier 2026).

Pour un setup multi-plateforme, trois piliers se détachent : **Claude Code** (propriétaire, écosystème d'extension le plus riche), **Codex CLI** (Apache-2.0) et **OpenCode** (MIT, multi-fournisseurs). **Copilot CLI** (GA le 25/02/2026) s'y ajoute pour les clients GitHub/Microsoft. Les autres outils sont soit des déclinaisons de ces bases (Kilo CLI est un fork d'OpenCode, Qwen Code un fork de Gemini CLI), soit des produits fermés dont la trajectoire est incertaine.

### Cited Findings

**Tableau A : agents de code (une ligne par outil)**

| Outil (éditeur) | Catégorie | Principe | Licence | Plateformes / modèles | Statut 2026-09 | Stars | Pertinence projet (agence) | Sources |
|---|---|---|---|---|---|---|---|---|
| **Claude Code** (Anthropic) | CLI + IDE + Desktop + Web/cloud | Agent terminal extensible : skills, subagents (imbriqués jusqu'à 5 niveaux), hooks, plugins, MCP, LSP, agent teams | Propriétaire (Anthropic Commercial Terms) | macOS/Linux/Windows (binaire natif) ; modèles Claude uniquement (API Anthropic, Bedrock, Google Cloud Agent Platform, Microsoft Foundry) | Très actif. v2.1.280 (22/09/2026, agrégateur ; version confirmée par la doc plugins). Modèles : Sonnet 5 (fin juin), Opus 5 (juillet), Fable 5.1 (septembre). Opus 5.5 par défaut selon agrégateur, non confirmé en doc officielle. Auto mode par défaut depuis le 14/08/2026 (Pro/Max/Team) | 147,7k | **Élevée**. Référence pour le modèle d'extension (plugins, marketplaces, eval). Lock-in sur les modèles Claude | [repo](https://github.com/anthropics/claude-code) [official docs] ; [What's new](https://code.claude.com/docs/en/whats-new) [official docs] ; [Havoptic, 22/09/2026](https://www.havoptic.com/tools/claude-code) [community, extrait] |
| **Codex** (OpenAI) | CLI (Rust) + extensions IDE + app desktop + cloud | Agent léger ; origine d'AGENTS.md ; SDK (`/sdk`) | Apache-2.0 (CLI) | macOS/Linux/Windows ; login ChatGPT (Plus/Pro/Business/Edu/Enterprise) ou clé API. GPT-6 Sol/Luna dans le sélecteur de modèles (rust-v0.156.1, 23/09/2026) | Très actif. rust-v0.156.0 (22/09/2026) : TUI plein écran, `/usage`, sessions worktree. GPT-5.5 retiré le 14/10/2026 selon une source faible | 126,1k | **Élevée**. CLI open source, écosystème OpenAI | [repo](https://github.com/openai/codex) ; [releases](https://github.com/openai/codex/releases) [official docs] ; [mean.ceo, 09/2026](https://blog.mean.ceo/codex-news-september-2026/) [community, extrait, fiabilité faible] |
| **OpenCode** (Anomaly, ex-SST ; dépôt `anomalyco/opencode`) | CLI/TUI + app desktop (bêta) | Agent open source multi-fournisseurs ; agents intégrés `build` / `plan` (lecture seule) / `general` ; écosystème de plugins (OmO) | MIT | Multi-fournisseurs (liste nv) | Très actif. Accès aux abonnements Claude cassé en janvier et mars 2026 (issues #8544, #10937, #18267) | 209,5k | **Élevée**. Base ouverte et multi-modèles, sous-jacente à Kilo CLI | [repo](https://github.com/anomalyco/opencode) [official docs] ; [issue #8544, 14/01/2026](https://github.com/anomalyco/opencode/issues/8544), [#10937, 28/01/2026](https://github.com/anomalyco/opencode/issues/10937), [#18267, 19/03/2026](https://github.com/anomalyco/opencode/issues/18267) [community] |
| **Gemini CLI → Antigravity CLI** (Google) | CLI | Gemini CLI : Apache-2.0, extensions, GEMINI.md, MCP. Antigravity CLI (`agy`) : binaire Go propriétaire, multi-agents en arrière-plan | Gemini CLI : Apache-2.0 ; `agy` : propriétaire (dépôt = issue tracker) | Gemini CLI reste servi aux licences Code Assist Standard/Enterprise et aux clés API payantes | Gemini CLI a **cessé de servir** les comptes gratuits, AI Pro et AI Ultra le 18/06/2026 (annonce à I/O, 19–20/05/2026). Discussion d'annonce : 301 votes négatifs | 107,1k | **Faible** pour un nouveau setup (instabilité) ; **à surveiller** : `agy` | [Discussion #27274](https://github.com/google-gemini/gemini-cli/discussions/27274) [official docs] ; [The Register, 20/05/2026](https://www.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605) [presse, extrait] ; [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli) [extrait] |
| **Cursor** (Anysphere → SpaceX / « SpaceXAI ») | IDE + CLI + agents cloud | IDE agentique | Propriétaire | Multi-modèles. Grok 4.6 annoncé comme modèle « first-party » (agrégateur, nv) | Rachat par SpaceX, **60 Md$ en actions**, clôturé le 14/08/2026. Valorisation 29,3 Md$ et plus de 3 Md$ d'ARR début 2026 (agrégateur) | n/a | **Moyenne**. Très répandu, mais le changement de propriétaire rend incertaines la politique de modèles et la gouvernance des données | [Seeking Alpha](https://seekingalpha.com/news/4633335-spacex-completes-60b-acquisition-of-cursor-as-musk-led-firm-tries-to-gain-edge-in-ai-coding) [presse, extrait] ; [SatNews, 13/08/2026](https://satnews.com/2026/08/13/spacex-finalizes-regulatory-procedures-to-close-60-billion-acquisition-of-ai-platform-cursor/) [presse, extrait] ; [SEC 10-Q SpaceX](https://www.sec.gov/Archives/edgar/data/0001181412/000162828026052535/spcx-20260630.htm) [official docs, extrait] ; [AI Agents Directory](https://aiagentsdirectory.com/news/ai-agents-news-brief-spacex-acquires-cursor-microsoft-updates-vs-code-and-agentic-ai-expansion) [community, extrait] |
| **GitHub Copilot** (coding agent + CLI) | CLI + agent cloud + IDE | Agent terminal autonome : mode autopilot, `/remote` (pilotage depuis github.com ou mobile) ; délégation depuis JetBrains | Propriétaire (dépôt `github/copilot-cli` = distribution et issues) | Multi-modèles (GPT-5 mini et GPT-4.1 inclus sans premium requests) | CLI **GA le 25/02/2026**. Intégration JetBrains en mai–juin 2026. Customisations agentiques dans l'API de métriques d'usage (17/09/2026) | 11,2k | **Élevée** pour les clients GitHub/Microsoft (gouvernance entreprise, métriques) | [Changelog GA, 25/02/2026](https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/) ; [JetBrains, 02/06/2026](https://github.blog/changelog/2026-06-02-introducing-copilot-cli-and-agentic-capabilities-enhancements-in-jetbrains-ides/) ; [metrics API, 17/09/2026](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) [official docs, extrait] |
| **Amp** (Amp Inc., spin-off de Sourcegraph en 12/2025) | CLI + VS Code | Agent « frontier » ; sous-agents Oracle (analyse) et Librarian (bibliothèques externes) ; AGENT.md | Propriétaire | Abonnements 20 $ / 200 $ + crédits. Gratuit avec abonnements ou clés du client (08/2026) | Actif. « 40 000 équipes début 2026 » (chiffre éditeur relayé, nv) | n/a | **Moyenne** | [Sourcegraph, page Amp](https://sourcegraph.com/amp) [vendor blog, extrait] ; [A. Dunlop, 2026](https://www.alexdunlop.com/writing/amp-vs-claude-code-worth-switching-2026) [community, extrait] |
| **Aider** | CLI | Pair programming terminal ; repo map, formats d'édition | Apache-2.0 | Multi-modèles | **Aucune release depuis v0.86.0 (09/08/2025)** | 49,1k | **Faible** (stagnation). Surtout d'intérêt historique | [releases](https://github.com/Aider-AI/aider/releases) [official docs] |
| **Cline** (Cline Bot Inc.) | VS Code, JetBrains, CLI, desktop, SDK | Modes Plan/Act | Apache-2.0 | Anthropic, OpenAI, Gemini, Bedrock, Vertex, Ollama, LM Studio | Actif. Nouveautés 2026 : équipes multi-agents, automatisations planifiées, Slack/Telegram/Discord, CI headless | 69,1k | **Moyenne-élevée**. Ouvert, multi-modèles, dans l'IDE | [repo](https://github.com/cline/cline) [official docs] |
| **Roo Code** | VS Code | Fork de Cline, « dev team of agents » | Apache-2.0 | — | **Fermé**. Annonce le 21/04/2026, archivage le 15/05/2026. Pivot vers Roomote (agent cloud centré Slack). Fork communautaire : Zoo Code (1,9k stars) | 24,3k (archivé) | **Nulle** (à migrer) | [repo archivé](https://github.com/RooCodeInc/Roo-Code) [official docs] ; [vibecodinghub](https://vibecodinghub.org/blog/roo-code-shutdown), [Bodega One](https://www.bodegaone.ai/blog/roo-code-shutdown-alternatives) [community, extrait] ; [Zoo Code](https://github.com/Zoo-Code-Org/Zoo-Code) |
| **Kilo Code** | VS Code, JetBrains, CLI, cloud, revue de PR | Modes Code / Plan / Ask / Debug. **Kilo CLI = fork d'OpenCode** | MIT | « 500+ modèles », facturés au tarif du fournisseur sans marge (claim éditeur) | Actif. Guide de migration pour les utilisateurs de Roo | 27,4k | **Moyenne** | [repo](https://github.com/Kilo-Org/kilocode) [official docs] ; [Kilo, guide de migration Roo](https://kilo.ai/articles/roo-to-kilo-migration-guide) [vendor blog, extrait] |
| **Goose** (ex-Block ; dépôt `aaif-goose/goose`) | Desktop + CLI + API | Agent généraliste extensible par MCP (70+ extensions). Réutilise les abonnements Claude, ChatGPT ou Gemini existants via ACP | Apache-2.0 | 15+ fournisseurs ; macOS/Linux/Windows | Actif. **Gouvernance neutre : Agentic AI Foundation (Linux Foundation)** | 54,6k | **Moyenne**. Neutralité de gouvernance | [repo](https://github.com/aaif-goose/goose) [official docs] |
| **Crush** (Charm) | CLI/TUI (Go) | Multi-modèles ; LSP ; MCP (stdio/http/sse) ; AGENTS.md + CRUSH.md ; Agent Skills | **FSL-1.1-MIT** (source-available, devient MIT après délai) | macOS, Linux, Windows, Android, *BSD | Actif | 28,3k | **Moyenne-faible** (restrictions de licence) | [repo](https://github.com/charmbracelet/crush) [official docs] |
| **Qwen Code** (Alibaba/Qwen) | CLI + plugins IDE + desktop/web | Fork de Gemini CLI v0.8.2, développé indépendamment depuis v0.1. Auto-Memory, Auto-Skills, SubAgents, Agent Teams | Apache-2.0 | Protocoles OpenAI, Anthropic, Gemini et Qwen ; Ollama/vLLM | v0.22.0 | 28,1k | **Moyenne**. Option open-weight | [repo](https://github.com/QwenLM/qwen-code) [official docs] |
| **Factory** (Droids) | CLI + plateforme | Agents « Droids » pour refactors, migrations, déploiements | Propriétaire | Multi-modèles (nv) | Levées : 150 M$ (04/2026, valorisation 1,5 Md$), 120 M$ (07/2026, 4 Md$), 200 M$ (09/2026, 5 Md$). « #1 Terminal-Bench » (claim éditeur, 2025) | n/a | **Moyenne** (cible entreprise) | [Factory, Series C](https://factory.ai/news/series-c) [vendor blog, extrait] ; [TFN, 09/2026](https://techfundingnews.com/factory-jumps-to-5b-in-5-months-with-200m-for-its-ai-droids/) [presse, extrait] ; [BusinessWire, 25/09/2025](https://www.businesswire.com/news/home/20250925993478/en/Factory-Unleashes-the-Droids-Raises-$50-Million-Series-B-from-NEA-Sequoia-Capital-NVIDIA-and-J.P.-Morgan) [vendor blog] |
| **Devin / Devin Desktop** (Cognition) | IDE (ex-Windsurf) + agent cloud | « Command center » en Kanban pour agents locaux et cloud ; Spaces (contexte partagé entre agents) ; support ACP | Propriétaire | Devin Cloud dès le plan Pro à 20 $ | Windsurf renommé **Devin Desktop le 02/06/2026**. Cascade en fin de vie le 01/07/2026, remplacé par Devin Local | n/a | **Moyenne** | [Devin blog, 06/2026](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, extrait] ; [FAQ](https://docs.devin.ai/desktop/devin-desktop-faq) [official docs, extrait] |
| **Jules** (Google) | Agent cloud asynchrone | Issue GitHub → VM → plan → PR | Propriétaire | Gemini 3.1 Pro (nv). Quotas : 15, 100 ou 300 tâches/jour selon le plan (nv) | **Contradiction** : « sorti de bêta » en 08/2025 (TechCrunch) vs « GA à I/O 2026 » (blog) | n/a | **Faible-moyenne** | [TechCrunch, 06/08/2025](https://techcrunch.com/2025/08/06/googles-ai-coding-agent-jules-is-now-out-of-beta) [presse, extrait] ; [abhs.in](https://www.abhs.in/blog/google-io-2026-developer-keynote-jules-coding-agent-managed-agents-code-mender-tpu8) [community, extrait] |
| **Kiro** (AWS) | IDE (+ mobile) | IDE centré sur le spec-driven development (voir §2) | Propriétaire | Modèles Claude via Bedrock | AWS Summit NY (06/2026) : **Kiro Mobile** (iOS) et palier **Pro Max**. Dates de lancement **contradictoires** selon les sources secondaires (re:Invent vs « lancement international 07/05/2026 ») | n/a | **Moyenne** (référence SDD) | [The Register, 17/06/2026](https://www.theregister.com/devops/2026/06/17/aws-hypes-continuous-agentic-devops-puts-kiro-in-your-pocket/5256365) [presse, extrait] ; [TechTimes, 17/06/2026](https://www.techtimes.com/articles/318546/20260617/aws-summit-new-york-2026-kiro-brings-aerospace-spec-standards-ai-coding.htm) [presse, extrait] |
| **Warp** | Terminal → « agentic development environment » | Agents Warp. Accueille des agents CLI tiers (Claude Code, Codex, Gemini CLI). « Warp Factories » (usines logicielles cloud) | **Client open source : AGPL-3.0, crates UI en MIT** | OpenAI présenté comme « founding sponsor » de l'ouverture du code | Ouverture récente (date nv) | 65,1k | **Moyenne** | [repo](https://github.com/warpdotdev/warp) [official docs] |
| **Zed** | Éditeur (Rust) | Éditeur multijoueur. **Origine de l'ACP** (Agent Client Protocol) | GPL-3.0-or-later + composants Apache-2.0 | macOS/Linux/Windows | Actif | 90,7k | **Moyenne** (client ACP) | [repo](https://github.com/zed-industries/zed) ; [ACP](https://github.com/agentclientprotocol/agent-client-protocol) [official docs] |
| **OpenHands** (ex All-Hands-AI) | Plateforme auto-hébergeable (Agent Canvas, Agent Server REST, Software Agent SDK, Automation Server, CLI, Cloud) | Agents de dev autonomes. Exécute aussi **Claude Code, Codex et Gemini via ACP** | MIT | Tout LLM (« LLM Profiles ») | v1.22.0 | 88,9k | **Moyenne-élevée**. Plateforme d'agents cloud auto-hébergeable | [repo](https://github.com/OpenHands/OpenHands) [official docs] |
| **Pi** (Mario Zechner / Earendil ; `earendil-works/pi`) | Toolkit + CLI | Minimaliste : API LLM unifiée, runtime d'agent, TUI. « Prompt système minimal, peu d'outils, extensions ». **Aucune restriction de permissions intégrée** (conteneuriser) | MIT | Multi-fournisseurs | Actif. Harness utilisé par qm, Sculptor, Archon, Gas Town, Omnigent | 108,7k | **Moyenne**. Base minimale pour un harness maison | [repo](https://github.com/earendil-works/pi) [official docs] |
| **Grok Build** (SpaceXAI / xAI) | CLI/TUI (Rust) | Harness plein écran. ACP, MCP, skills, plugins, sandbox, checkpoints. Mode headless | Apache-2.0 (pas de contributions externes) | Modèles non précisés | Dépôt créé le **14/07/2026** | 27,0k | **À surveiller** (lié à Cursor/SpaceX) | [repo](https://github.com/xai-org/grok-build) [official docs] |
| **DeepSeek Harness (dsh)** | CLI + web UI | « Everything is a plugin » (architecture Cordis) | MIT | Modèles non précisés | **Developer preview**, dépôt créé le **13/08/2026**. Déjà intégré à Spec Kit | 233,9k | **À surveiller** | [repo](https://github.com/deepseek-ai/deepseek-harness) [official docs] |
| **Kimi Code CLI** (Moonshot) | CLI (TS) | Remplace le Kimi CLI Python (archivé) | Ni MIT ni Apache-2.0 (licence exacte nv) | Kimi | Dépôt créé le 22/05/2026 | 7,6k | Faible | [kimi-code](https://github.com/MoonshotAI/kimi-code) ; [kimi-cli archivé](https://github.com/MoonshotAI/kimi-cli) [official docs] |
| **Mistral Vibe** | CLI | Agent CLI minimal | Apache-2.0 | Mistral | Créé le 08/12/2025 | 5,0k | Faible-moyenne (souveraineté UE) | [repo](https://github.com/mistralai/mistral-vibe) [official docs] |
| **Continue** | IDE + CLI | « Open-source coding agent » | Apache-2.0 | Multi | Actif | 36,0k | Faible-moyenne | [repo](https://github.com/continuedev/continue) [official docs] |
| **ZCode** (Z.ai) / **MiMo Code** (Xiaomi) | CLI | Harnesses d'éditeurs de modèles chinois | ZCode : Apache-2.0 ; MiMo : MIT | GLM / MiMo | Créés le 20/09/2026 (ZCode) et le 10/06/2026 (MiMo) | 6,4k / 13,4k | À surveiller | [ZCode](https://github.com/zai-org/ZCode) ; [MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code) [official docs] |
| **Hermes Agent** (Nous Research) / **OpenClaw** | Agents personnels | Hermes : boucle d'apprentissage qui crée et raffine ses propres skills (compatible agentskills.io). OpenClaw : assistant généraliste | Hermes : MIT | Multi-fournisseurs ; messageries (Slack, Telegram…) | Actifs, très populaires | 248,2k / 390,3k | Hors cœur coding. Intérêt : modèle de skills auto-appris | [Hermes](https://github.com/NousResearch/hermes-agent) ; [OpenClaw](https://github.com/openclaw/openclaw) [official docs] |

**Événements structurants (chronologie 2026)**
- **Janvier–mars 2026 : abonnements Claude bloqués dans les harnesses tiers.**
  - Des issues OpenCode rapportent la perte d'accès via les abonnements Claude Pro/Max : « The Claude Subscription Issue is back » (14/01), « Anthropic Subscription Key not working anymore » (28/01), « Claude code 0auth broked!? » (19/03). — [#8544](https://github.com/anomalyco/opencode/issues/8544), [#10937](https://github.com/anomalyco/opencode/issues/10937), [#18267](https://github.com/anomalyco/opencode/issues/18267) [community]
  - Le README d'OmO revendique : « Anthropic blocked OpenCode because of us. » — [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) [official docs du projet, claim]
  - Aucune explication officielle d'Anthropic n'est citée dans le fil #8544.
- **Avril–mai 2026 : fermeture de Roo Code.** « We don't believe IDEs are the future of coding. » Roo Code revendique 3 M de téléchargements cumulés. — [vibecodinghub](https://vibecodinghub.org/blog/roo-code-shutdown) [community, extrait] ; [repo archivé](https://github.com/RooCodeInc/Roo-Code)
- **19/05–18/06/2026 : transition Gemini CLI → Antigravity CLI.**
  - Le dépôt Gemini CLI « remains available… Apache 2.0 ». Le remplaçant est propriétaire.
  - Réactions : « we're making the project closed source », plaintes sur la consommation de tokens d'Antigravity. — [Discussion #27274](https://github.com/google-gemini/gemini-cli/discussions/27274) [official docs + community]
  - **Contradiction** : le README de Gemini CLI mentionne toujours l'offre gratuite (60 req/min, 1 000 req/jour), alors que l'annonce officielle y met fin. — [README](https://github.com/google-gemini/gemini-cli)
- **02/06/2026 : Windsurf devient Devin Desktop** ; Cascade est en fin de vie le 01/07. — [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, extrait]
- **14/08/2026 : SpaceX finalise le rachat d'Anysphere/Cursor** (environ 391 M d'actions de classe A, filiale de SpaceXAI). — [Seeking Alpha](https://seekingalpha.com/news/4633335-spacex-completes-60b-acquisition-of-cursor-as-musk-led-firm-tries-to-gain-edge-in-ai-coding) [presse, extrait]
  - Annonce initiale : [Quartz](https://qz.com/spacex-buying-cursor-anysphere-60-billion-deal-061626) [presse, extrait ; date d'annonce nv]
- **Multi-harness par défaut dans les dépôts.** Le dépôt Zed maintient à la fois `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` et `.agents/skills`. — [zed](https://github.com/zed-industries/zed) [official docs]

### Inferences
- **Churn élevé.** En neuf mois, un agent a fermé (Roo), un autre a été retiré aux particuliers (Gemini CLI), un IDE a été renommé et a perdu son agent (Windsurf/Cascade), un leader a changé de propriétaire (Cursor), et Anthropic a restreint l'accès des tiers. Les investissements méthodologiques d'une agence doivent donc viser des **artefacts portables** (Markdown, Agent Skills, MCP), et non un harness précis.
- **Tiers pour un setup multi-plateforme (proposition)** :
  - **T1** : Claude Code, Codex CLI, OpenCode ; Copilot CLI si le client est sur GitHub.
  - **T2** : Cline ou Kilo (IDE ouverts), Goose (gouvernance neutre), OpenHands (auto-hébergement), Pi (base minimale).
  - **À surveiller** : `agy`, DeepSeek Harness, Grok Build, Devin Desktop (ACP), Warp (désormais open source).
  - **À éviter** : Roo, Aider (stagnant), Gemini CLI en offre grand public.
- **Spectre de licences à contrôler** pour un usage agence : AGPL (Warp, Claude Squad), FSL (Crush), SUL-1.0 (OmO), Commons Clause (Task Master), ELv2 (Phoenix). En usage interne c'est généralement sans effet ; c'est problématique si l'agence redistribue ou héberge l'outil pour ses clients. Point à valider juridiquement.
- **Stars peu fiables en 2026.** DeepSeek Harness dépasse 233k stars en six semaines ; ponytail (§7) 144k en trois mois ; Hermes compte 44k issues ouvertes. Ces valeurs ne doivent pas servir de critère de sélection. Inférence : aucune source sur une éventuelle manipulation.

### Gaps
- **Cursor** : produit 2026 (versions, Composer, agents cloud, politique de modèles après le rachat) non consulté (cursor.com bloqué). Le statut de Grok 4.6 comme modèle « first-party » repose sur un agrégateur.
- **Kiro** : fonctionnement exact des specs et du CLI non consulté (kiro.dev bloqué). Dates de lancement contradictoires.
- **Codex** : export OpenTelemetry, système de plugins/hooks 2026 et politique multi-fournisseurs non vérifiés (developers.openai.com bloqué ; `docs/config.md` renvoie vers la doc externe).
- **Copilot « Agent HQ »** (agents tiers dans GitHub) : non vérifié en 2026.
- **Non couverts** : JetBrains (Junie ou successeur), Augment/Auggie (dépôt de 280 stars seulement), Trae, Replit, Tabnine, Antigravity IDE.
- « Muse » / « Muse Code », cité par Superpowers et Spec Kit : non identifié.
- Prise en charge d'AGENTS.md par Claude Code : non vérifiée.
- Raison officielle des blocages Anthropic de janvier 2026 : non trouvée.

---

## 2. Harnesses et méthodes : principe, rôles, artefacts, adaptation, plateformes, critiques

### Takeaway
Les méthodes les plus adoptées se répartissent en quatre familles, et toutes convergent vers des **artefacts Markdown versionnés** et une **distribution multi-harness** :
1. **Spec-driven** : Spec Kit, OpenSpec, Kiro, Agent OS, GSD, BMAD.
2. **Discipline par skills** : Superpowers, Compound Engineering.
3. **Orchestration multi-agents et mémoire** : OmO, Gas Town + Beads, ccpm, Task Master.
4. **Boucles autonomes** : Ralph.

La distribution se fait via des skills au standard Agent Skills, des plugins ou des « integration keys ». Superpowers annonce 15 hôtes, BMAD 42 plateformes, Compound Engineering 14 hôtes, OpenSpec plus de 30 outils.

Les critiques documentées portent sur :
- la verbosité et l'« illusion de travail » des specs ;
- l'absence de chemin léger pour les petites tâches ;
- l'évolution des specs sur un existant (brownfield) ;
- les coûts en tokens des approches multi-agents.

### Cited Findings

**Tableau B : méthodes et harnesses (une ligne par outil)**

| Méthode / harness | Principe | Rôles | Artefacts produits | Adaptation (type ou échelle de projet) | Plateformes | Licence | Statut / stars | Critiques / limites | Sources |
|---|---|---|---|---|---|---|---|---|---|
| **Superpowers** (obra / Jesse Vincent) | Bibliothèque de skills + workflow obligatoire : brainstorming (socratique) → git worktree → plan (tâches de 2–5 min avec chemins exacts) → développement par subagents (revue par tâche) → TDD RED-GREEN-REFACTOR → revue de code → clôture de branche. Principes : « TDD, systematic over ad-hoc, complexity reduction » | Pas de personas ; subagents implémenteur et reviewer | Design, plan, commits TDD | Nouvelles skills via le guide *writing-skills*, qui doivent fonctionner sur tous les hôtes. Pas de profils par type de projet | Claude Code, Codex (app/CLI), Cursor, Devin CLI, Factory Droid, Gemini CLI, Copilot CLI, Grok Build, Kimi Code, OpenCode, Pi, Qwen Code, Hermes, Antigravity, Muse | MIT | 290,4k ; harness d'éval `superpowers-evals` | Pas de critique publiée trouvée (gap) | [repo](https://github.com/obra/superpowers) [official docs] |
| **BMAD-METHOD** | « Agile AI-driven development », humain aux commandes. Boucle Clarify → Plan → Build & Verify → Learn & Adjust | Au moins : Analyste (Mary), PM (John), Architecte (Winston), Développeur (Amelia, qui porte aussi sprint planning et rétrospective d'epic), UX (Sally) | Brief, PRD, architecture, epics/stories, sprint plan. Phase 4 = `sprint-planning → build → code-review` depuis v6.11 | **Scale-adaptive** : implémentation directe pour les changements clairs, planification profonde sinon. En v6.12, « Build » décide du niveau de cérémonie après investigation. **Modules** : Builder, Creative Intelligence Suite, Test Architect, Loop, Game Dev Studio. Personas personnalisables via `customize.toml` « sans changer qui est l'agent ». Configuration TOML en couches | 42 plateformes (v6.10) : plugin Claude Code, marketplace Codex, Cursor via Skills CLI, Amp, OpenHands… | MIT | v6.12.0 (04/09/2026) ; v6.11.0 (10/08) ; v6.10.0 (03/07) ; 53,4k | v6.11 réduit le cœur de 14 à 8 skills (signal de complexité antérieure, inférence). Changements cassants fréquents | [repo](https://github.com/bmad-code-org/BMAD-METHOD) ; [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases) ; [docs/fr/reference/agents.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/agents.md) ; [customize.toml](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/bmad-agent-architect/customize.toml) [official docs] |
| **Spec Kit** (GitHub) | SDD en trois workflows indépendants : SDD, bug-fix, idea-assessment. Commandes `/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement`, `-converge` | Pas de personas ; des « bundles » regroupent un setup par rôle | `constitution.md`, `spec.md`, `plan.md`, `tasks.md`, rapports de convergence ; verdict go / needs-clarification / kill (idea-assessment) | **Extensions** (catalogue communautaire : Jira Mirror, DocGuard, Ralph Loop…). **Presets** (gouvernance : « Secure Development Assurance », « OpenUP », « Autonomous Run »). **Workflows** avec « slots ». **Bundles**. Overrides locaux au projet | Copilot par défaut (mode skills) + « integration keys » : Antigravity (`agy`), DeepSeek Harness, Muse Code, Docker Agent… ; Python 3.11+ et uv requis | MIT | 1.0.10 (22/09/2026) ; 138,5k | Issue #75 : « SpecKit creates the illusion of work, generating a bunch of text ». #1174 : proposition de « tinySpec » pour les petites tâches. #1191 et #916 : difficile de faire évoluer des specs existantes | [repo](https://github.com/github/spec-kit) ; [releases](https://github.com/github/spec-kit/releases) [official docs] ; [#75](https://github.com/github/spec-kit/issues/75), [#1174](https://github.com/github/spec-kit/issues/1174), [#1191](https://github.com/github/spec-kit/issues/1191), [#916](https://github.com/github/spec-kit/issues/916) [community] |
| **OpenSpec** (Fission AI) | SDD léger. « Fluid over rigid », « brownfield-first », « agreement before code ». Commandes `/opsx:explore`, `:propose`, `:apply`, `:archive` | — | `openspec/specs/` (référence courante) ; `openspec/changes/<change>/{proposal.md, specs/ (deltas), design.md, tasks.md}` ; archivage | Pas de gates de phase ; `explore` lit le code existant | 30+ assistants ; syntaxe d'appel propre à chaque outil ; Node ≥ 20.19 | MIT | 69,9k | Se dit plus léger que Spec Kit (« rigid gates ») et plus ouvert que Kiro (« IDE propriétaire, Claude only ») : **claims de l'éditeur** | [repo](https://github.com/Fission-AI/OpenSpec) [official docs] |
| **Kiro specs** (AWS) | Spec avant le code, intégrée à l'IDE | — | `requirements.md` (notation EARS), `design.md`, `tasks.md` ; fichiers de « steering » (nv) | nv | Kiro IDE (+ mobile) ; Claude via Bedrock | Propriétaire | voir Tableau A | Lock-in IDE (critique formulée par OpenSpec) | [digitalapplied](https://www.digitalapplied.com/blog/amazon-kiro-aws-agentic-ide-complete-guide) [community, extrait] |
| **Agent OS** (Builder Methods) | Trois piliers : « Standards Discovery » (extraire les conventions du code), « Standards Deployment » (injecter les standards pertinents selon le contexte), « Spec Shaping » | — | Standards, specs, `config.yml`, `profiles/` | **Profils par stack** (`profiles/default/global`), « any language, any framework » | Claude Code, Cursor, Antigravity, autres | MIT | 5,4k | — | [repo](https://github.com/buildermethods/agent-os) [official docs] |
| **GSD / GSD Core** (TÂCHES → open-gsd) | Meta-prompting et context engineering : Discuss → Plan → Execute → Verify → Ship, « one phase at a time » contre la dégradation du contexte | — | `PROJECT.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`, dossiers de phase, plans | Phases et jalons | Claude Code, OpenCode, Antigravity CLI, Kimi, Kilo, Codex, Copilot, Cursor, Windsurf | MIT | Dépôt d'origine **archivé le 26/06/2026** (64,5k) → `open-gsd/gsd-core` (9,8k, créé le 22/05/2026) | Instabilité de gouvernance du projet | [ancien repo](https://github.com/gsd-build/get-shit-done) ; [gsd-core](https://github.com/open-gsd/gsd-core) [official docs] |
| **Compound Engineering** (Every) | « Each unit of engineering work should make subsequent units easier ». Boucle brainstorm → plan → work → simplify → review (multi-agents) → **compound** (codifier les apprentissages). « 80 % planning et review, 20 % exécution » | Agents de review spécialisés | Documentation capitalisée | Apprentissages propres au projet, capitalisés à chaque cycle | 14 hôtes (Claude Code, Codex, Cursor, Cline, Grok Build, Kimi Code, Devin CLI, Copilot, OpenCode, Pi, omp…) par **conversion automatique de format** | MIT | 25,2k ; 36 skills | — | [repo](https://github.com/EveryInc/compound-engineering-plugin) [official docs] |
| **SuperClaude** | Configuration de Claude Code par injection d'instructions comportementales | 20 agents, 7 modes comportementaux | — | 30 commandes, 8 intégrations MCP | **Claude Code uniquement**. Système de plugins prévu en v5, « no ETA » | MIT | v4.3.0 ; 23,9k | Mono-plateforme | [repo](https://github.com/SuperClaude-Org/SuperClaude_Framework) [official docs] |
| **oh-my-openagent (OmO)**, ex oh-my-opencode | Orchestration multi-modèles : « The future isn't picking one winner; it's orchestrating them all. » Mot-clé `ultrawork`/`ulw` | Orchestrateur, Ultrawork Planner, Architect Consult, Librarian, Explore, Multimodal Looker, agents d'arrière-plan. Team Mode : un lead + jusqu'à 8 agents | — | **Routage par catégorie de tâche** (`ultrabrain`, `deep-*`, `visual-engineering`, `quick`) et prompts ajustés par famille de modèles | OpenCode (édition Ultimate) ; couche de compatibilité Claude Code ; Codex CLI (édition Light) ; OmO Native (bêta) | **SUL-1.0** (source-available) | 69,3k | Télémétrie activée par défaut (opt-out). L'auteur déclare **24 000 $ de tokens** dépensés. Confusion de noms de paquets | [repo](https://github.com/code-yeongyu/oh-my-openagent) [official docs] |
| **Task Master** (Hamster) | PRD → `tasks.json` : analyse de complexité, dépendances ; serveur MCP (36 tools) | — | `tasks.json` | — | Cursor, Windsurf, VS Code, Q Developer CLI, Claude Code, Codex CLI ; 10+ fournisseurs de modèles | **MIT + Commons Clause** | 28,1k | Licence non OSI | [repo](https://github.com/eyaltoledano/claude-task-master) [official docs] |
| **ccpm** (Automaze) | « Every line of code must trace back to a specification. » PRD → epic → GitHub Issues → worktrees → agents parallèles ; rapports standup via scripts | — | PRD, epics, tâches, issues GitHub | — | v2 = Agent Skill indépendante du harness : Claude Code, Factory, Codex, OpenCode, Amp, Cursor | MIT | 8,4k | La v1 (commandes `/pm:*`) est archivée | [repo](https://github.com/automazeio/ccpm) [official docs] |
| **Beads (bd)** | Issue tracker en graphe, adossé à Dolt, servant de mémoire à l'agent : `bd ready`, `--claim` atomique, dépendances, `bd prime`, `bd remember` | — | `.beads/` (Dolt), export `issues.jsonl` | — | Claude Code, Codex, Droid, Cursor… (`bd setup --list`) | MIT | 27,4k ; déplacé de `steveyegge` vers `gastownhall` | — | [repo](https://github.com/gastownhall/beads) [official docs] |
| **Gas Town** | « Multi-agent workspace manager » : état persistant dans des hooks git (worktrees) | Mayor (coordination), Polecats (workers), Crew (humain), Witness (santé par rig), Deacon (superviseur transverse), Refinery (merge queue bisectante) | Convoys, beads, hooks, **molecules** (templates de workflow), rigs | Les molecules servent de templates | Claude Code (défaut), Copilot, Codex, Gemini, Cursor, Kiro + presets (auggie, amp, opencode, pi, omp) | MIT | 18,2k | Nécessite un Scheduler « to prevent API rate limit exhaustion ». Prérequis lourds (Go, Dolt, tmux) | [repo](https://github.com/gastownhall/gastown) [official docs] |
| **Ralph loop** (pattern de G. Huntley) | Boucle où chaque itération démarre une instance neuve à **contexte vierge**, jusqu'à ce que le PRD soit terminé. Mémoire = git + `progress.txt` + `prd.json`, et AGENTS.md enrichi à chaque itération | — | `prd.json`, `progress.txt`, commits, AGENTS.md | — | snarktank/ralph : Amp (défaut), Claude Code. Plugin officiel **`ralph-loop`** (Claude Code). ralph-orchestrator (Rust, multi-CLI, 3,2k). Extension Spec Kit « Ralph Loop » | MIT (snarktank) | 21,8k | « Stories must fit within a single context window ». Exige des boucles de feedback (typecheck, tests, CI), sinon les erreurs se cumulent d'une itération à l'autre | [snarktank/ralph](https://github.com/snarktank/ralph) ; [plugin ralph-loop](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop) ; [ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator) [official docs] |
| **Archon** (coleam00) | « Harness builder » : workflows YAML déterministes (plan, implémentation, validation, revue, PR) | — | `.archon/workflows/<pack>/<workflow>/` | **Un workflow du dépôt remplace le défaut packagé de même nom** | Claude Code, Codex, Pi | MIT | 23,5k ; pivot depuis la v1 (RAG et gestion de tâches) | — | [repo](https://github.com/coleam00/Archon) [official docs] |
| **Plugins et marketplaces Claude Code** | Paquet versionné : skills, agents, hooks, `.mcp.json`, `.lsp.json`, monitors, `bin/`, `settings.json` (active un agent comme thread principal) | — | `.claude-plugin/plugin.json`, `marketplace.json` | Marketplaces privées d'équipe ; managed settings. **`claude plugin eval`** compare le plugin à une baseline sans plugin (09/2026) | Claude Code (d'autres méthodes réutilisent le format par conversion) | — | `claude-plugins-official` (curé, 36,6k) + `claude-community` (après review) | — | [doc plugins](https://code.claude.com/docs/en/plugins) [official docs] |
| **Conductor** (extension Google) | SDD : spécifier, planifier, implémenter | — | — | — | Antigravity, Claude Code | Apache-2.0 | 3,7k | — | [repo](https://github.com/gemini-cli-extensions/conductor) [official docs] |
| **ruflo** (ex claude-flow) | « Swarms » multi-agents, mémoire adaptative, fédération | — | — | — | Claude Code, Codex, Hermes… | MIT | 73,1k | Discours très marketing (« The original agent harness ») | [repo](https://github.com/ruvnet/ruflo) [official docs] |
| **wshobson/agents** | Marketplace de plugins multi-harness | — | — | — | Claude Code, Codex, Cursor, OpenCode, Copilot, Antigravity, Pi | nv | 39,9k | — | [repo](https://github.com/wshobson/agents) [official docs] |

**Standards d'interopérabilité** (le « bus » commun aux méthodes)
- **Agent Skills.** Un dossier contient un `SKILL.md` (nom, description, instructions) et, en option, des scripts, références et assets. Chargement progressif (*progressive disclosure*) en trois temps : découverte → activation → exécution. Format « originally developed by Anthropic, released as an open standard ». — [agentskills/agentskills](https://github.com/agentskills/agentskills) (Apache-2.0, 25,6k) [official docs] ; [anthropics/skills](https://github.com/anthropics/skills) (177,7k) [official docs]
- **AGENTS.md** : « a simple, open format for guiding coding agents ». Licence MIT, 24,6k stars. Le README ne mentionne pas de gouvernance. — [agentsmd/agents.md](https://github.com/agentsmd/agents.md) [official docs]
- **ACP (Agent Client Protocol)** : standardise la communication éditeur ↔ agent. Apache-2.0 ; SDK Kotlin, Java, Python, Rust et TypeScript. Adopté par Goose, Grok Build, OpenHands (qui exécute Claude Code, Codex et Gemini via ACP) et Devin Desktop [extrait]. — [ACP](https://github.com/agentclientprotocol/agent-client-protocol) ; [OpenHands](https://github.com/OpenHands/OpenHands) ; [Grok Build](https://github.com/xai-org/grok-build) [official docs]
- **Gouvernance neutre.** Goose fait partie de l'**Agentic AI Foundation** (Linux Foundation). — [goose](https://github.com/aaif-goose/goose) [official docs]

### Inferences
- **Consensus émergent.** Les méthodes les plus récentes (BMAD v6.11–6.12, Superpowers, Compound Engineering, ccpm v2, GSD Core) se sont restructurées **en skills portables**, abandonnant les commandes propres à un outil. Le couple « Agent Skills + AGENTS.md + MCP » devient le plus petit dénominateur commun de fait.
- **Tension entre rigueur et coût de cérémonie.** Spec Kit (lourd) et OpenSpec (léger) sont aux deux extrémités. BMAD tente l'arbitrage automatique (« Build détermine la cérémonie »). Les issues Spec Kit montrent que la question est ouverte côté praticiens.
- **Les rôles « agiles » se compriment.** Chez BMAD, le Dev absorbe sprint planning et rétrospective ; Superpowers se passe de personas. La valeur semble se déplacer des personas vers **les points de contrôle** : TDD, revue, vérification avant complétion. C'est une inférence, sans évaluation disponible.
- **Deux voies pour la mémoire de projet** : fichiers d'état en Markdown (GSD, Ralph, OpenSpec) ou graphe transactionnel (Beads/Dolt). Pour des projets clients multi-sessions, c'est un choix d'architecture à tester dans le POC.

### Gaps
- **Critiques publiées du SDD.** B. Böckeler, « Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl » (martinfowler.com, 10/2025) et Marmelab (« The waterfall strikes back », 11/2025) n'ont pas pu être consultées (domaines bloqués). À récupérer pour la synthèse ; non cité ici faute de vérification.
- **Évaluation.** Aucune comparaison indépendante et mesurée de BMAD, Spec Kit, OpenSpec, Superpowers ou GSD sur un même jeu de tâches n'a été trouvée. Les seules « preuves » sont les stars et des claims d'éditeurs.
- **Kiro** : steering files et hooks non vérifiés. **Tessl** (registry de specs) non couvert.
- **Agentic AI Foundation** : l'appartenance d'AGENTS.md et de MCP à l'AAIF n'a pas été vérifiée dans cette collecte ; seul Goose est confirmé.
- **Liste complète des agents BMAD v6.12** : seuls cinq rôles ont été vus ; Test Architect, Tech Writer, etc. restent nv.

---

## 3. Noyau générique + spécialisation par type de projet : comment les méthodes existantes s'y prennent

### Takeaway
Aucune méthode n'offre une **taxonomie explicite de « types de projet »** du genre site vitrine, e-commerce, application mobile ou pipeline data. La spécialisation passe par **douze mécanismes génériques** combinables : contexte hiérarchique, constitution, presets et bundles, modules de domaine, profils de stack, personas surchargeables, skills, workflows avec override local, cérémonie adaptative, routage de modèles par rôle, mémoire persistante et packaging multi-harness. Les plus aboutis pour une logique « noyau + packs » sont les **presets et bundles de Spec Kit**, les **modules et personas de BMAD**, les **profils d'Agent OS**, les **packs de workflows d'Archon** et les **plugins et marketplaces de Claude Code**, qui offrent aussi une évaluation contre baseline.

### Cited Findings

| # | Mécanisme de spécialisation | Où (exemples) | Granularité | Portabilité | Sources |
|---|---|---|---|---|---|
| 1 | **Contexte hiérarchique** (fichiers d'instructions projet, puis sous-dossier) | AGENTS.md (Codex, Crush, Zed…), CLAUDE.md, GEMINI.md, CRUSH.md ; AGENT.md chez Amp [extrait] ; « steering » chez Kiro (nv) | Projet et répertoire | Élevée si AGENTS.md. Plusieurs fichiers coexistent en pratique (Zed) | [zed](https://github.com/zed-industries/zed) ; [crush](https://github.com/charmbracelet/crush) [official docs] |
| 2 | **Constitution et gouvernance** | Spec Kit : `constitution.md` + **presets de gouvernance** (« Secure Development Assurance », « OpenUP », « Autonomous Run ») | Organisation et projet | Moyenne (Spec Kit + integration keys) | [spec-kit releases](https://github.com/github/spec-kit/releases) [official docs] |
| 3 | **Bundles par rôle / overrides locaux** | Spec Kit : « Extensions add capabilities, presets adapt existing behavior, workflows automate steps, and bundles package a role-based setup », avec overrides locaux au projet | Rôle et projet | Moyenne | [spec-kit](https://github.com/github/spec-kit) [official docs] |
| 4 | **Modules de domaine** (expansion packs) | BMAD : Game Dev Studio, Creative Intelligence Suite, Test Architect, Loop ; **Builder** pour créer ses propres modules | Domaine | Élevée (42 plateformes) | [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) [official docs] |
| 5 | **Profils de stack et standards extraits du code** | Agent OS : `profiles/`, « Standards Discovery » puis « Deployment » contextuel | Stack technique | Moyenne | [agent-os](https://github.com/buildermethods/agent-os) [official docs] |
| 6 | **Personas surchargeables à identité fixe** | BMAD `customize.toml` : « Customize the persona and menu… without changing who the agent is » ; configuration TOML en couches (v6.11) | Rôle | Élevée | [customize.toml](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/bmad-agent-architect/customize.toml) ; [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases) [official docs] |
| 7 | **Skills comme unité de spécialisation** | Agent Skills (progressive disclosure) ; Superpowers *writing-skills* ; plugins Claude Code (skills, agents, hooks, MCP, LSP, `settings.json` qui fixe l'agent principal) ; `/skill-doctor` mesure le coût en contexte de chaque skill | Tâche ou capacité | Élevée | [agentskills](https://github.com/agentskills/agentskills) ; [plugins](https://code.claude.com/docs/en/plugins) ; [What's new, sem. 36](https://code.claude.com/docs/en/whats-new) [official docs] |
| 8 | **Workflow-as-code avec override** | Archon : `.archon/workflows/<pack>/…`, le dépôt remplace les défauts. Spec Kit : workflows et « workflow slots ». Gas Town : molecules. Claude Code : « dynamic workflows » (des dizaines à des centaines de subagents pilotés par un script, 05/2026) | Processus | Moyenne | [Archon](https://github.com/coleam00/Archon) ; [gastown](https://github.com/gastownhall/gastown) ; [What's new, sem. 22](https://code.claude.com/docs/en/whats-new) [official docs] |
| 9 | **Cérémonie adaptée à l'échelle** | BMAD : implémentation directe vs planification profonde, « Build » juge après investigation (v6.12). Proposition « tinySpec » chez Spec Kit (#1174). OpenSpec sans gates. GSD une phase à la fois | Taille et risque du changement | — | [BMAD releases](https://github.com/bmad-code-org/BMAD-METHOD/releases) ; [#1174](https://github.com/github/spec-kit/issues/1174) ; [OpenSpec](https://github.com/Fission-AI/OpenSpec) |
| 10 | **Routage de modèles par rôle ou catégorie** | OmO : catégories `ultrabrain` / `deep` / `visual-engineering` / `quick`. CrewAI : `llm_overlay` pour router les rôles vers des modèles. Claude Code : modèle par teammate (spawn prompt > définition > variable d'environnement > lead), `fallbackModel` (jusqu'à 3) | Rôle | Faible (propre à chaque outil) | [OmO](https://github.com/code-yeongyu/oh-my-openagent) ; [crewAI releases](https://github.com/crewAIInc/crewAI/releases) ; [agent teams](https://code.claude.com/docs/en/agent-teams) [official docs] |
| 11 | **Mémoire et état persistants** comme porteurs de spécificités | Beads (`bd remember`, `bd prime`) ; GSD (`STATE.md`, `ROADMAP.md`) ; Ralph (`progress.txt` + AGENTS.md enrichi) ; OpenSpec (baseline des specs) ; étape « compound » de Compound Engineering | Projet | Élevée (fichiers) | [beads](https://github.com/gastownhall/beads) ; [gsd-core](https://github.com/open-gsd/gsd-core) ; [ralph](https://github.com/snarktank/ralph) ; [compound](https://github.com/EveryInc/compound-engineering-plugin) |
| 12 | **Packaging multi-harness et méta-harness** | Conversion de format (Compound Engineering, 14 hôtes ; Superpowers, 15) ; marketplace multi-harness (wshobson) ; méta-harnesses qui abstraient le harness lui-même (Omnigent, qm, §4) | Distribution | Élevée | [compound](https://github.com/EveryInc/compound-engineering-plugin) ; [superpowers](https://github.com/obra/superpowers) ; [omnigent](https://github.com/omnigent-ai/omnigent) |
| + | **Auto-amélioration et optimisation des skills** | GEPA `optimize_anything`, livré comme Agent Skill : 55 % → 82 % sur Jinja via des skills auto-apprises (claim du projet). Hermes crée ses propres skills. autoharness distille des skills à partir des sessions. `claude plugin eval` | Skill × modèle | Moyenne | [gepa](https://github.com/gepa-ai/gepa) ; [hermes-agent](https://github.com/NousResearch/hermes-agent) ; [autoharness](https://github.com/tigerless-labs/autoharness) ; [What's new, sem. 37](https://code.claude.com/docs/en/whats-new) |

### Inferences
- **Architecture « noyau + packs » implicite.** L'état de l'art suggère trois couches.
  1. **Noyau générique** indépendant du harness : cycle court (clarifier → planifier → implémenter avec TDD et revue → vérifier → capitaliser), artefacts Markdown (spec/proposal, plan/tasks, state/progress), standards (AGENTS.md, Agent Skills, MCP).
  2. **Packs par type de projet** : l'équivalent d'un preset ou bundle Spec Kit, d'un module BMAD, d'un profil Agent OS, d'un workflow pack Archon ou d'un plugin Claude Code. Ils regroupent contraintes, skills de domaine, gates de qualité et choix de modèles.
  3. **Adaptateurs de harness** : conversion de format façon Compound Engineering ou Superpowers.
- **Le « type de projet » est rarement la bonne unité seule.** Les méthodes spécialisent selon quatre axes orthogonaux : **domaine** (modules BMAD), **stack** (profils Agent OS), **gouvernance / risque** (presets Spec Kit) et **taille du changement** (cérémonie adaptative). Pour une agence, un type de projet correspondrait à une **combinaison** de ces axes. C'est une hypothèse à tester dans le POC.
- **Précédent de méthode d'évaluation.** L'évaluation « avec vs sans pack », comme `claude plugin eval` contre une baseline sans plugin, fournit un protocole directement réutilisable pour mesurer la valeur d'une spécialisation.

### Gaps
- Aucune source n'évalue empiriquement l'apport d'un module, preset ou profil par rapport au noyau seul.
- Aucune méthode trouvée ne cible explicitement les projets d'agence : multi-clients, confidentialité, livrables non-code comme maquettes, contenus ou recette.
- La portabilité **sémantique** des skills entre modèles (même skill, comportement différent selon le modèle) n'est pas documentée. OmO ajuste les prompts par famille de modèles, ce qui suggère que le problème existe.

---

## 4. Orchestration parallèle (locale, multi-sessions, cloud)

### Takeaway
Le parallélisme s'est **déplacé des outils tiers vers les harnesses** : subagents imbriqués et en arrière-plan, messagerie inter-sessions et agent teams (expérimental) dans Claude Code ; équipes d'agents dans Cline et Qwen Code ; Team Mode d'OmO ; command center de Devin Desktop. Parallèlement, plusieurs orchestrateurs tiers ont disparu ou changé de nom (Vibe Kanban en arrêt progressif, Crystal devenu Nimbalyst). Les primitives stables sont **git worktree + isolation (conteneur ou VM) + file de tâches partagée**. Le coût en tokens croît linéairement avec le nombre d'agents : c'est documenté par Anthropic.

### Cited Findings

**Tableau C : orchestration parallèle**

| Outil | Type | Principe | Licence | Agents supportés | Statut | Stars | Pertinence | Sources |
|---|---|---|---|---|---|---|---|---|
| **Agent teams Claude Code** | Natif, local | Un lead et des teammates, chacun dans son contexte ; **task list partagée** (verrouillage de fichier, dépendances) ; **mailbox** JSON (`~/.claude/teams/{team}/inboxes/`) ; hooks `TeammateIdle`, `TaskCreated`, `TaskCompleted` | Propriétaire | Claude | **Expérimental** (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Limites : pas de reprise des teammates in-process, une équipe par session, pas d'équipes imbriquées. « Start with 3–5 teammates ». Coût en tokens linéaire | — | Élevée (référence) | [agent teams](https://code.claude.com/docs/en/agent-teams) [official docs] |
| **Autres primitives Claude Code** | Natif | Subagents en arrière-plan par défaut (07/2026), imbriqués jusqu'à 5 niveaux (06/2026), mode fork (08/2026) ; **cross-session messaging** (08/2026) ; vue `claude agents` (05/2026) ; dynamic workflows (05/2026) ; `/goal` (05/2026) ; Routines cloud (04/2026) ; **self-hosted environments** en bêta publique Team/Enterprise (08/2026) | Propriétaire | Claude | Actif | — | Élevée | [What's new](https://code.claude.com/docs/en/whats-new) [official docs] |
| **Claude Managed Agents** | Cloud, API | Harness géré par Anthropic : sandbox, sessions longues, mémoire, multi-agent (research preview), exécutions planifiées, coffre de credentials | Propriétaire | Claude | Bêta publique depuis le **08/04/2026**. Prix : tokens + **0,08 $ par heure de session**. Clients cités : Notion, Rakuten, Asana, Sentry, Atlassian… | — | Moyenne (agents « produit » côté client) | [Claude blog, 08/04/2026](https://claude.com/blog/claude-managed-agents) [vendor blog] |
| **Devin Desktop** | IDE + cloud | Vue Kanban de tous les agents locaux et cloud ; Spaces | Propriétaire | Devin + agents ACP | Depuis 06/2026 | — | Moyenne | [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, extrait] |
| **Vibe Kanban** (Bloop) | App locale / cloud auto-hébergé | Kanban + workspaces isolés (worktrees) + revue de diff + preview | Apache-2.0 | 10+ (Claude Code, Codex, Gemini CLI, Copilot, Amp, Cursor, OpenCode, Droid, Qwen…) | **Arrêt progressif** (« Vibe Kanban is sunsetting ») | 28,2k | Faible (fin de vie) | [repo](https://github.com/BloopAI/vibe-kanban) [official docs] |
| **Claude Squad** | TUI | tmux + git worktrees, une branche par session | **AGPL-3.0** | Claude Code, Codex, Gemini, Aider, OpenCode, Amp | Actif | 8,5k | Moyenne | [repo](https://github.com/smtg-ai/claude-squad) [official docs] |
| **Sculptor** (Imbue) | Desktop | Workspaces isolés (clones), revue et merge ; skills intégrées (spec, mocks, bug-fix) | MIT | Claude Code, Pi, tout agent terminal | « Experimental research preview » ; macOS (Apple Silicon) et Linux | 232 | Faible | [repo](https://github.com/imbue-ai/sculptor) [official docs] |
| **container-use** (Dagger) | Serveur MCP | Un conteneur + une branche git par agent | Apache-2.0 | Claude Code, Cursor, Goose, VS Code (MCP) | Expérimental | 4,0k | Moyenne (isolation) | [repo](https://github.com/dagger/container-use) [official docs] |
| **Nimbalyst** (ex Crystal, stravu) | Desktop | Sessions Codex et Claude Code en worktrees parallèles | nv | Codex, Claude Code | Renommé | 3,1k | Faible | [repo](https://github.com/stravu/crystal) [official docs] |
| **cmux** (manaflow) | Terminal macOS (Ghostty) | Onglets verticaux et notifications pour agents | nv | Claude Code, Codex, Gemini, OpenCode, Amp | Créé le 28/01/2026 | 27,3k | Faible-moyenne | [repo](https://github.com/manaflow-ai/cmux) [official docs] |
| **Superset** / **Emdash** | IDE agentique / ADE | Orchestrer de nombreux agents en parallèle (« 100+ » annoncés par Superset) ; Emdash open source (YC W26), intégrations Jira/Linear | nv | Multi | Actifs | 14,5k / 5,8k | Faible-moyenne | [Superset](https://github.com/superset-sh/superset) ; [Emdash](https://github.com/generalaction/emdash) [official docs] |
| **Omnigent** | Méta-harness | Couche d'orchestration commune au-dessus de Claude Code, Codex, Cursor, OpenCode, Hermes, Pi, Antigravity, OpenClaw, Grok Build, Devin et d'agents YAML. Politiques (shell, budget de tokens), sandboxes (Modal, Daytona, K8s), sessions partagées | Apache-2.0 | 10+ harnesses | Créé le 11/06/2026 | 10,2k | **Moyenne** (abstraction du harness) | [repo](https://github.com/omnigent-ai/omnigent) [official docs] |
| **qm** (Y Combinator, `yc-software`) | Harness « multiplayer » (Slack + web) | Workspace isolé par employé, collaboration en canaux ; mémoire, fichiers, permissions et sandboxes par utilisateur ou salle ; crons et webhooks | MIT | Pi, OpenCode, Codex, Claude Code | Créé le 29/07/2026 | 15,2k | Moyenne (modèle « agent d'équipe ») | [repo](https://github.com/yc-software/qm) [official docs] |
| **Omnara** | Agents durables | « Open-source alternative to Claude Managed Agents » | nv | Multi | Actif | 2,9k | Faible | [repo](https://github.com/omnara-ai/omnara) [official docs] |
| **Gas Town / OmO Team Mode / Cline / Qwen Code** | Intégrés aux harnesses | Voir §1–2 : Mayor/Polecats ; lead + 8 agents ; « multi-agent teams » ; « Agent Teams » | — | — | — | — | — | Voir §1–2 |
| **Agents cloud d'éditeurs** | Cloud | Codex cloud (chatgpt.com/codex), Copilot coding agent, Jules, Devin Cloud, Kilo Cloud, OpenHands Cloud, Factory, Cursor (nv) | Propriétaires (OpenHands : MIT) | — | Voir §1 | — | Selon le client | Voir §1 |
| **Conductor** (Melty Labs) | App Mac | Agents parallèles en worktrees | nv | nv | **Non vérifié en 2026** (site bloqué, aucun dépôt public trouvé) | — | nv | — |

### Inferences
- Pour un POC, il faut **commencer par les primitives natives** (subagents, worktrees, messagerie inter-sessions) et les isolations standard (worktree, conteneur via container-use, sandboxes). Les orchestrateurs tiers sont volatils : Vibe Kanban est en arrêt progressif, Crystal a été renommé.
- Les **méta-harnesses** (Omnigent, qm) apparaissent en juin–juillet 2026. Ils répondent au besoin d'une agence multi-harness (politiques, budgets, sessions partagées), mais n'ont que trois mois de recul.
- Les recommandations d'Anthropic (3 à 5 teammates, commencer par la recherche et la revue plutôt que l'implémentation parallèle, éviter les éditions concurrentes d'un même fichier) donnent des **hypothèses de départ** pour les expériences de coordination.

### Gaps
- Conductor (Melty Labs) : statut 2026 inconnu.
- Aucune mesure indépendante du gain de débit ou de qualité du parallélisme par rapport à son surcoût en tokens (sujet de l'autre chercheur « coordination »).
- Licences de Superset, Emdash, cmux et Nimbalyst : nv.

---

## 5. Frameworks pour construire ses propres agents

### Takeaway
Tous les frameworks majeurs sont en version ≥ 1 et publient à un rythme soutenu : releases hebdomadaires pour Microsoft Agent Framework et Pydantic AI en septembre 2026. Le vocabulaire a glissé vers le **« harness »**, avec Deep Agents (« batteries-included agent harness »), les topics GitHub « harness » d'OpenAI Agents SDK et de Pydantic AI, et trueforge. Pour un POC centré sur le travail de projet, les options les plus directes sont :
- le **Claude Agent SDK** (le harness Claude Code en bibliothèque, soumis aux Commercial Terms) ;
- **OpenAI Agents SDK** ou **Pydantic AI** (multi-fournisseurs, sandbox et évaluations) ;
- **Deep Agents / LangGraph** pour les graphes durables ;
- **DSPy + GEPA** pour l'optimisation de prompts et de skills par modèle.

### Cited Findings

**Tableau D : frameworks**

| Framework | Langages | Licence | Version (date) | Points clés 2026 | Stars | Pertinence POC | Sources |
|---|---|---|---|---|---|---|---|
| **Claude Agent SDK** | Python, TS | MIT (SDK) ; **usage régi par les Anthropic Commercial Terms** ; CLI Claude Code embarquée | nv | `query()`, `ClaudeSDKClient`, outils custom sous forme de serveurs MCP in-process, hooks, subagents, skills, permissions. Renommé depuis « Claude Code SDK ». Pas d'agent teams en mode `-p` / SDK | 8,1k (py) / 1,8k (ts) | **Élevée** (harness Claude réutilisable) | [py](https://github.com/anthropics/claude-agent-sdk-python) [official docs] ; [agent teams](https://code.claude.com/docs/en/agent-teams) |
| **Claude Managed Agents** | API | Propriétaire | Bêta 04/2026 | Harness hébergé (voir §4) | — | Moyenne | [blog](https://claude.com/blog/claude-managed-agents) [vendor blog] |
| **OpenAI Agents SDK** | Python, JS | MIT | py v0.22.3 (17/09/2026) | Sandbox : isolation Unix-local, réseau Docker. Sessions (compaction), realtime/voix, MCP SDK v1 et v2, guardrails avec rédaction des sorties rejetées | 29,7k / 3,9k | Élevée (multi-agents, sandbox, multi-fournisseurs nv) | [releases](https://github.com/openai/openai-agents-python/releases) [official docs] |
| **LangGraph + Deep Agents** | Python (+ TS) | MIT | langgraph 1.2.12 (21/09/2026) | `interrupt()` avec `response_schema`, `trace_policy`. **Deep Agents** : harness complet (planning, filesystem, subagents, mémoire, skills, HITL) + CLI « Deep Agents Code » ; tout LLM avec tool calling | 42,2k / 29,7k | Élevée (graphes durables, HITL) | [releases](https://github.com/langchain-ai/langgraph/releases) ; [deepagents](https://github.com/langchain-ai/deepagents) [official docs] |
| **CrewAI** | Python | MIT | v1.15.22 (16/09/2026) | Flows conversationnels déclaratifs ; plateforme AMP ; A2A ; `llm_overlay` (routage des rôles vers des modèles) | 58,9k | Moyenne (métaphore des rôles) | [releases](https://github.com/crewAIInc/crewAI/releases) [official docs] |
| **Microsoft Agent Framework** | Python, .NET | MIT | py 1.19.0 / .NET 1.22.0 (18/09/2026) | Présenté comme la convergence d'AutoGen et de Semantic Kernel (nv dans cette collecte : la page des releases n'en dit rien). Vector stores, MCP, hosting Azure, checkpoints. Les dépôts AutoGen (61,1k) et SK (28,6k) restent actifs | 13,7k | Moyenne (clients Microsoft) | [releases](https://github.com/microsoft/agent-framework/releases) ; [autogen](https://github.com/microsoft/autogen) ; [semantic-kernel](https://github.com/microsoft/semantic-kernel) [official docs] |
| **Google ADK** | Python, Java, Kotlin, Go, TypeScript | Apache-2.0 | Release environ toutes les 2 semaines (version nv) | Moteur d'exécution à base de graphe (routage, boucles, retries) ; délégation A2A (Task API) ; MCP ; déploiement Cloud Run / Vertex AI Agent Engine ; « model-agnostic », optimisé pour Gemini | 21,6k | Moyenne | [repo](https://github.com/google/adk-python) [official docs] |
| **Pydantic AI** | Python | MIT | **v2.48.0 (22/09/2026)** ; branche v1 maintenue (v1.107.6, 16/09/2026) | Exécution durable (Temporal), `LLMJudge` / `GEval`, OTel par run. **`TypeSafeModel` pour Jev** (routage structuré, remplissage d'arguments) | 20,1k | Élevée (typage, évaluations, Jev) | [releases](https://github.com/pydantic/pydantic-ai/releases) [official docs] |
| **Mastra** | TypeScript | Apache-2.0 (cœur) + **Mastra Enterprise License** (`ee/`) | nv | Agents, workflows (graphe), HITL suspend/resume, « Observational Memory », évaluations, routage vers 40+ fournisseurs, création de serveurs MCP | 28,3k | Moyenne (stack JS de l'agence) | [repo](https://github.com/mastra-ai/mastra) [official docs] |
| **smolagents** (Hugging Face) | Python | Apache-2.0 | v1.26.0 (29/05, année 2026 inférée d'après la séquence de versions) | Agents « qui pensent en code » ; activité en baisse | 29,5k | Faible | [releases](https://github.com/huggingface/smolagents/releases) [official docs] |
| **DSPy** | Python | MIT | 3.4.0b1 (11/09/2026) ; 3.3.1 (21/08/2026) | GEPA intégré (multi-proposal), ReActV2 (tool calling natif), « Flex » (optimisation de la structure du programme), RLM | 38,2k | Élevée pour l'**optimisation par modèle** | [releases](https://github.com/stanfordnlp/dspy/releases) [official docs] |
| **GEPA** | Python | MIT | nv | Évolution réflexive de prompts, code et configs sur une frontière de Pareto, guidée par les traces d'exécution (« Actionable Side Information »). API `optimize_anything`. Intégrations : DSPy, MLflow, Pydantic AI, Opik, ADK. Livré comme Agent Skill. Claims du projet : 35× moins de rollouts que GRPO ; MATH 67 % → 93 % ; agents de code 55 % → 82 % (Jinja) ; « 90× moins cher qu'Opus 4.1 » (benchmark Databricks) | 6,7k | Élevée (adapter les skills par modèle) | [repo](https://github.com/gepa-ai/gepa) [official docs, chiffres du projet] ; [arXiv 2507.19457](https://arxiv.org/abs/2507.19457) [preprint, non re-consulté] |
| **Pi** (toolkit) | TS | MIT | — | API LLM unifiée + runtime d'agent + TUI : base minimale pour un harness maison | 108,7k | Moyenne | [repo](https://github.com/earendil-works/pi) |
| **OpenHands Software Agent SDK** | Python (+ client TS) | MIT | v1.22.0 | SDK + serveur d'agents + automatisation ; ACP | 88,9k | Moyenne | [repo](https://github.com/OpenHands/OpenHands) |
| **trueforge** (TrueFoundry) | TS | nv | Créé le 23/07/2026 | « The open-source agent harness — the runtime layer that turns an LLM into a working agent » | 5,9k | À surveiller | [repo](https://github.com/truefoundry/trueforge) [official docs] |

### Inferences
- Pour tester « noyau générique + spécialisation » **indépendamment d'un CLI commercial**, trois bases conviennent : Pydantic AI, OpenAI Agents SDK et Deep Agents. Elles sont multi-fournisseurs, sous licence MIT, avec évaluations et OTel. Le Claude Agent SDK maximise la fidélité à Claude Code, au prix du lock-in sur les modèles et des Commercial Terms.
- **DSPy/GEPA** est la seule approche outillée pour **dériver une variante de skill ou de prompt par modèle** à partir d'un évaluateur. C'est l'alternative systématique aux prompts ajustés à la main par famille de modèles (OmO).

### Gaps
- Dates de GA (1.0) de Microsoft Agent Framework, Pydantic AI v2 et Google ADK non trouvées.
- Statut officiel d'AutoGen (maintenance ou non) non vérifié.
- Version et licence du SDK TypeScript de Claude Agent : nv.
- Statut de publication de GEPA (acceptation en conférence) : nv.

---

## 6. Observabilité et suivi d'usage

### Takeaway
Claude Code dispose de l'export **OpenTelemetry natif le plus complet** : métriques, événements, traces en bêta, avec des attributs par skill, agent, serveur MCP et source de requête, et un verrouillage via managed settings. **ccusage** couvre plus de 18 CLI à partir de leurs logs locaux, mais ne fournit que des estimations de coût. Côté backends auto-hébergeables :
- **Langfuse** : MIT, **appartient à ClickHouse depuis janvier 2026** ;
- **Phoenix** : ELv2 ; il expose un CLI, des skills et un MCP pour Claude Code, Cursor et Codex ;
- **OpenLIT** : Apache-2.0, OTLP natif, observabilité dédiée aux agents de code.

### Cited Findings

**Tableau E : observabilité**

| Outil | Type | Licence | Points clés | Stars | Pertinence | Sources |
|---|---|---|---|---|---|---|
| **Claude Code OTel** | Export natif | — | `CLAUDE_CODE_ENABLE_TELEMETRY=1`. **Métriques** : `session.count`, `lines_of_code.count`, `pull_request.count`, `commit.count`, `cost.usage` (USD), `token.usage` (entrée, sortie, cache), `code_edit_tool.decision`, `active_time.total`. **Événements** : `user_prompt`, `assistant_response`, `tool_result`, `tool_decision`, `api_request`, `api_error`, corrélés par `prompt.id`. **Traces (bêta)** : `interaction` → `llm_request` / `tool` / `hook`, propagation de `TRACEPARENT`. Attributs `agent.name`, `skill.name`, `mcp_server.name`, `query_source` (main ou subagent), dépôt VCS optionnel. `OTEL_RESOURCE_ATTRIBUTES` pour l'imputation par équipe ou centre de coût. Contenus (prompts, sorties d'outils) seulement sur opt-in. Managed settings qui verrouillent la destination OTLP | — | **Élevée** (mesures du POC) | [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) [official docs] |
| **Claude Code `/usage`, `/skill-doctor`** | Intégré | — | `/usage` décompose les limites du plan par skill, subagent, plugin et MCP (05/2026). `/skill-doctor` affiche le coût en contexte et la fréquence d'usage de chaque skill (09/2026). Diagnostics de cache : compteur de cache (08/2026), causes probables des cache misses (09/2026, agrégateur) | — | Élevée | [What's new](https://code.claude.com/docs/en/whats-new) [official docs] ; [StationX](https://app.stationx.net/articles/claude-code-september-2026) [community, extrait] |
| **ccusage** | CLI local | MIT | Analyse les logs JSONL locaux. **18+ CLI** : Claude Code, Codex, OpenCode, Copilot CLI, Gemini CLI, Amp, Droid, Codebuff, Hermes, pi, Goose, OpenClaw, Kilo, Kimi, Qwen, Antigravity, Grok Build, ZCode. Rapports quotidiens, mensuels, par session et par blocs de 5 h ; statusline ; réécriture en Rust. **Coûts estimés à partir des prix LiteLLM, pas de la facturation officielle** | 18,7k | **Élevée** (vue multi-CLI homogène) | [repo](https://github.com/ccusage/ccusage) [official docs] |
| **Langfuse** | Plateforme LLM (traces, évaluations, prompts) | MIT (cœur) + `ee/` | Auto-hébergement (Docker, K8s/Helm, Terraform). « Since January 2026 we're part of ClickHouse » | 35,0k | Élevée (backend auto-hébergé) | [repo](https://github.com/langfuse/langfuse) [official docs] |
| **Arize Phoenix** | Observabilité et évaluation | **ELv2** | Basé sur OTel et OpenInference ; auto-hébergé. Intégration aux agents de code (Claude Code, Cursor, Codex) via CLI, skills pré-construites et MCP distant | 11,6k | Moyenne-élevée | [repo](https://github.com/Arize-ai/phoenix) [official docs] |
| **OpenLIT** | Observabilité OTel-native | Apache-2.0 | Récepteur OTLP (4317/4318), backend ClickHouse. Sessions d'agents de code (prompts, appels LLM, fichiers, commandes shell, tokens) pour Claude Code, Cursor et Codex. Règles, évaluations | 2,8k | Moyenne-élevée | [repo](https://github.com/openlit/openlit) [official docs] |
| **Helicone** | Gateway IA + observabilité | Apache-2.0 | 100+ modèles, fallback, suivi des coûts ; auto-hébergement Docker/Helm ; actif | 6,2k | Moyenne (proxy de coûts) | [repo](https://github.com/Helicone/helicone) [official docs] |
| **Opik** (Comet) / **OpenLLMetry** (Traceloop) | Traces et évaluations / instrumentation OTel | Apache-2.0 / Apache-2.0 | Opik intègre GEPA | 22,2k / 7,4k | Moyenne | [opik](https://github.com/comet-ml/opik) ; [openllmetry](https://github.com/traceloop/openllmetry) ; [gepa](https://github.com/gepa-ai/gepa) |
| **LangSmith** | SaaS LangChain | Propriétaire (nv) | Routage des traces depuis les threads LangGraph (sdk 0.4.4) ; tracing intégré à Deep Agents | — | Moyenne (si stack LangChain) | [langgraph releases](https://github.com/langchain-ai/langgraph/releases) ; [deepagents](https://github.com/langchain-ai/deepagents) |
| **Copilot usage metrics API** | API | — | Inclut les customisations agentiques du CLI (17/09/2026) | — | Moyenne (clients GitHub) | [Changelog](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) [official docs, extrait] |

### Inferences
- **Pile de mesure réaliste pour le POC** : OTel natif de Claude Code vers OpenLIT, Phoenix ou Langfuse auto-hébergé, plus ccusage pour comparer les autres CLI à partir de leurs logs, plus les métriques d'usage de Copilot si nécessaire. Les attributs `skill.name` et `agent.name` permettent d'**imputer les coûts à une spécialisation** (pack ou type de projet), ce qui est central pour la question de recherche.
- **Hétérogénéité.** Les autres CLI n'ont pas d'OTel documenté dans cette collecte. La comparaison entre plateformes reposera donc probablement sur des logs locaux et des estimations (ccusage), avec le biais des prix LiteLLM.

### Gaps
- OTel de Codex, d'Antigravity/Gemini CLI, de Copilot CLI et d'OpenCode : non vérifié (documentation bloquée ou absente des README).
- Conventions sémantiques OpenTelemetry GenAI pour les agents : statut non vérifié (opentelemetry.io bloqué).
- Licence et offre de LangSmith en 2026 : nv.

---

## 7. Nouveautés notables juillet–septembre 2026 (dont la catégorie « decision model » autour de Jev)

### Takeaway
Le trimestre a été marqué par :
- des nouveaux modèles Anthropic (Sonnet 5, Opus 5, Fable 5.1) et l'arrivée de GPT-6 (Sol/Luna) dans Codex ;
- la consolidation du marché (Cursor chez SpaceX, levées de Factory) ;
- une vague de **nouveaux harnesses d'éditeurs de modèles** (Grok Build, DeepSeek Harness, ZCode ; MiMo Code en juin) et de **méta-harnesses** (qm ; Omnigent en juin) ;
- des outils de documentation et de contexte pour agents (OpenWiki, Graft) ;
- la sortie de furtivité de **Jev (TypeSafe AI)**, premier « decision model » : il produit des décisions typées avec une confiance, au lieu de tokens. Il est déjà branché dans Pydantic AI et dans des plugins de harness.

### Cited Findings
- **Anthropic / Claude Code** [official docs, sauf mention] :
  - **Claude Sonnet 5** (semaine du 29/06–03/07/2026) : modèle par défaut des sièges Pro, Team Standard et Enterprise ; contexte natif de 1M tokens.
  - **Claude Opus 5** (20–24/07/2026) : Opus par défaut, 1M de contexte, fast mode à 10 $ / 50 $ par MTok.
  - **Claude Fable 5.1** (31/08–04/09/2026) : 1M de contexte.
  - Juillet : navigateur intégré, artefacts qui appellent les connecteurs MCP, simulateur iOS en bêta, plugin **Claude Security** (scan de vulnérabilités multi-agents).
  - Août : **cross-session messaging**, **self-hosted environments** (bêta), **auto mode** par défaut le 14/08, `/design`, `--restricted` pour les harnesses d'évaluation.
  - Septembre : `/skill-doctor`, **`claude plugin eval`**, `maxEffortLevel`.
  - Source principale : [What's new, semaines 27–37](https://code.claude.com/docs/en/whats-new).
  - « Projects » en bêta (threads parallèles, mémoire partagée) et Opus 5.5 par défaut en v2.1.280 : [Releasebot](https://releasebot.io/updates/anthropic/claude-code), [Havoptic](https://www.havoptic.com/tools/claude-code) [community, extrait, non confirmé].
- **OpenAI / Codex** :
  - rust-v0.156.0 (22/09/2026) et rust-v0.156.1 (23/09/2026) : sélecteur de modèles « GPT-6 Sol or Luna » ; TUI plein écran, `/usage`. — [releases](https://github.com/openai/codex/releases) [official docs]
  - GPT-5.5 derrière Codex. — [NVIDIA blog](https://blogs.nvidia.com/blog/openai-codex-gpt-5-5-ai-agents/) [vendor blog, extrait, date nv]
  - Retrait de GPT-5.5 annoncé pour le 14/10/2026. — [mean.ceo](https://blog.mean.ceo/codex-news-september-2026/) [community, extrait, fiabilité faible]
- **SpaceXAI** :
  - **Grok Build** : harness Rust sous Apache-2.0, dépôt créé le 14/07/2026. — [repo](https://github.com/xai-org/grok-build) [official docs]
  - Rachat de Cursor clôturé le 14/08/2026 (voir §1).
- **DeepSeek Harness (dsh)** : dépôt créé le 13/08/2026 ; MIT, developer preview, architecture de plugins Cordis. Écosystème immédiat : dsh-desktop, awesome-dsh-plugin, open-design (« Best DeepSeek Harness Design Plugin », 97,7k stars). — [repo](https://github.com/deepseek-ai/deepseek-harness) ; [open-design](https://github.com/nexu-io/open-design) [official docs]
- **ZCode** (Z.ai, 20/09/2026, Apache-2.0) — [repo](https://github.com/zai-org/ZCode). **MiMo Code** (Xiaomi, 10/06/2026, MIT) — [repo](https://github.com/XiaomiMiMo/MiMo-Code) [official docs]
- **qm** (YC, 29/07/2026), harness « multiplayer » dans Slack et sur le web. — [repo](https://github.com/yc-software/qm). **Omnigent** (11/06/2026), méta-harness. — [repo](https://github.com/omnigent-ai/omnigent) [official docs]
- **LangChain OpenWiki** (22/06/2026, MIT) : « a CLI that writes and maintains agent documentation for your codebase ». — [repo](https://github.com/langchain-ai/openwiki) [official docs]
- **Contexte et outillage pour agents** :
  - Graft (03/07/2026), graphe de code pour le contexte. — [repo](https://github.com/trailhq/Graft)
  - Cloudflare `security-audit-skill` (18/06/2026). — [repo](https://github.com/cloudflare/security-audit-skill)
  - Google ARTEMIS (13/08/2026), automatisation Android intégrée à Antigravity, Codex et Claude Code, « 99%+ sur AndroidWorld » (claim). — [repo](https://github.com/google/artemis)
  - opencodex (18/06/2026), proxy qui branche n'importe quel LLM sur Codex et Claude Code. — [repo](https://github.com/lidge-jun/opencodex)
  - autoharness (skills auto-distillées). — [repo](https://github.com/tigerless-labs/autoharness)
  - Tous [official docs du projet].
- **Skill virale « ponytail »** (créée le 12/06/2026, 144,6k stars) : « think like the laziest senior dev… the best code is the code you never wrote » (YAGNI). Signal de l'appétit pour des skills de **retenue** plutôt que de génération. — [repo](https://github.com/DietrichGebert/ponytail) [community]
- **Méthodes** :
  - Spec Kit 1.0.8–1.0.10 (17–22/09/2026) : presets de gouvernance, workflow slots, intégrations DSH, Muse et Docker Agent. — [releases](https://github.com/github/spec-kit/releases)
  - BMAD v6.10 (03/07 : `bmad-loop`), v6.11 (10/08 : 8 skills cœur), v6.12 (04/09 : cérémonie adaptative). — [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases)
  - GSD migre vers `open-gsd/gsd-core` (archivage le 26/06/2026). — [repo](https://github.com/gsd-build/get-shit-done) [official docs]
- **Marché** :
  - Factory lève 120 M$ (07/2026, 4 Md$) puis 200 M$ (09/2026, 5 Md$). — [TFN](https://techfundingnews.com/factory-jumps-to-5b-in-5-months-with-200m-for-its-ai-droids/) [presse, extrait]
  - Fin de vie de Cascade (01/07/2026). — [Devin blog](https://devin.ai/blog/windsurf-is-now-devin-desktop) [vendor blog, extrait]
- **Catégorie « decision model » : Jev (TypeSafe AI)**. Liste brève ; l'analyse relève d'un autre chercheur.
  - **Ce que c'est.** Un modèle « System One » **non autorégressif** : entrée = état non structuré ; sortie = **décisions typées probabilistes avec un score de confiance**, décrit comme « a smart if statement ». Sorti de furtivité le **15/09/2026** avec **40 M$ de seed**. — [TypeSafe blog](https://typesafe.ai/blog/introducing-system-one-models-and-jev) [vendor blog, extrait] ; [MindStudio](https://www.mindstudio.ai/blog/jev-system-one-model-launch) [community, extrait]
  - **Claims de performance (éditeur, incohérents entre sources)** : « jusqu'à 100× plus rapide et 100× moins cher » selon TypeSafe ; « 193× faster, 445× cheaper » dans le titre de Tom's Hardware ; « 194× » dans un autre extrait. « Can't hallucinate » : claim marketing. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/typesafe-ais-jev-offers-an-alternative-to-llms-that-claims-to-be-193x-faster-and-445x-cheaper-system-one-type-model-is-bespoke-for-probabilistic-decision-making) [presse, extrait]
  - **Intégrations déjà visibles** :
    - Pydantic AI **`TypeSafeModel`** (« structured routing and argument filling », `typesafe_boolean_threshold`). — [releases](https://github.com/pydantic/pydantic-ai/releases) [official docs]
    - **browser-use/jev-ultrafast** (16/09/2026, « fastest and cheapest web agent », 18,6k stars). — [repo](https://github.com/browser-use/jev-ultrafast)
    - **fast-jev-compaction**, plugin Claude Code qui remplace le résumé de compaction par des décisions Jev : chaque appel d'outil est scoré, les éléments obsolètes sont supprimés ou tronqués, le reste est conservé verbatim (17/09/2026). — [repo](https://github.com/tamaratran/fast-jev-compaction) [community]
    - Billet LangChain « Building a harness with Jev » (titre seul). — [LangChain](https://www.langchain.com/blog/building-a-harness-with-jev) [vendor blog, extrait]
    - « Lancement le plus rapidement adopté de Vercel ». — [Startup Fortune](https://startupfortune.com/typesafe-ais-decision-model-jev-becomes-vercels-fastest-adopted-launch/) [presse, extrait, fiabilité faible]

### Inferences
- **Les éditeurs de modèles publient désormais leur propre harness open source** : xAI/SpaceXAI, DeepSeek, Z.ai, Xiaomi, Moonshot, Mistral, Alibaba (Qwen). Le harness devient un **canal de distribution des modèles**. Pour un setup multi-plateforme, il vaut mieux cibler les **standards** communs (ACP, MCP, Agent Skills, AGENTS.md) que chaque harness.
- Les decision models comme Jev visent les **micro-décisions du harness** : routage, choix d'outil, compaction, arrêt ou continuation. Ils pourraient réduire le coût des boucles d'orchestration. L'effet réel est à évaluer (renvoyé au chercheur « économie / routage »).

### Gaps
- Fondateurs de TypeSafe : un extrait cite un « co-créateur de ChatGPT et du RLHF ». Non vérifié, donc non retenu.
- Benchmarks de Jev et référentiel de comparaison des chiffres « 100× / 193× / 445× » : inconnus (sources bloquées).
- Autres acteurs de la catégorie « decision model » : aucun trouvé.
- Aucune couverture fiable de JetBrains, Cursor 3.x ou GitHub Universe 2026 (s'il a eu lieu) : recherche impossible (budget épuisé).
- Date d'ouverture du code de Warp et date d'annonce de l'arrêt de Vibe Kanban : nv.

---

## 8. Implications pour le POC / questions ouvertes

### Takeaway
Pour sentinel, l'état de l'art pousse vers un POC structuré en trois couches. D'abord un **noyau générique portable** : Agent Skills + AGENTS.md + MCP, et des artefacts Markdown pour la spec, le plan, les tâches et l'état. Ensuite des **packs de spécialisation par type de projet**, inspirés des presets et bundles Spec Kit, des modules BMAD, des profils Agent OS et des workflow packs Archon. Enfin des **adaptateurs** vers 2 à 3 harnesses. Ce POC serait instrumenté par l'OTel de Claude Code et par ccusage, et évalué « avec vs sans pack » comme le fait `claude plugin eval`.

### Cited Findings
- Évaluation contre baseline sans plugin : `claude plugin eval` (09/2026) ; `--restricted` pour les harnesses d'évaluation (08/2026). — [What's new](https://code.claude.com/docs/en/whats-new) [official docs]
- Attribution des coûts par skill et par agent via OTel (`skill.name`, `agent.name`, `query_source`). — [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) [official docs]
- Distribution multi-hôtes par conversion de format (Compound Engineering, 14 hôtes) et override local (Archon). — [compound](https://github.com/EveryInc/compound-engineering-plugin) ; [Archon](https://github.com/coleam00/Archon) [official docs]
- Optimisation de skills par modèle via un évaluateur (GEPA `optimize_anything`). — [gepa](https://github.com/gepa-ai/gepa) [official docs]

### Inferences
- **Choix des harnesses du POC.** Claude Code (référence : plugins, eval, OTel), Codex CLI (open source, famille GPT-6) et OpenCode (open source, multi-fournisseurs, base de Kilo). Ajouter Copilot CLI si un client pilote est sur GitHub Enterprise. Éviter toute dépendance à Gemini CLI en offre grand public, à Roo et à Vibe Kanban.
- **Deux chemins de cérémonie à tester** sur des types de projets d'agence : un chemin « tiny » (proposition → tâches → implémentation TDD → revue) et un chemin « complet » (brief → PRD → architecture → epics → sprint), avec une **règle de bascule explicite** en s'inspirant du « Build détermine la cérémonie » de BMAD v6.12. À mesurer : coût, délai, défauts, effort de relecture humaine.
- **Parallélisme** : commencer par subagents + worktrees + messagerie inter-sessions ; n'introduire agent teams (expérimental, coût linéaire) que pour la recherche et la revue, conformément à la doc Anthropic.
- **Registre des risques** :
  - churn des outils (Roo, Gemini CLI, Vibe Kanban, GSD, Windsurf/Cascade) ;
  - ToS des abonnements dans les harnesses tiers (blocages Anthropic de janvier–mars 2026) ;
  - licences non OSI (SUL-1.0, Commons Clause, FSL, ELv2) et AGPL ;
  - changement de propriétaire de Cursor ;
  - confidentialité client (préférer self-hosted environments, OpenHands auto-hébergé ou sandboxes contrôlées).

### Gaps (questions ouvertes)
1. **Taxonomie** : quels « types de projet » d'agence retenir (site vitrine, e-commerce, application mobile, API/data, maintenance TMA), et comment les décomposer selon les axes domaine × stack × gouvernance × taille du changement ?
2. **Valeur marginale des packs** : un pack spécialisé bat-il le noyau seul, et de combien, à coût égal ? Aucune donnée publique n'existe ; c'est la mesure centrale du POC.
3. **Portabilité sémantique** : une même skill se comporte-t-elle de façon équivalente sur Claude, GPT-6 et les modèles open-weight ? Faut-il des variantes par modèle (approche OmO) ou une optimisation automatique (GEPA) ?
4. **Mémoire de projet** : fichiers Markdown (GSD, OpenSpec, Ralph) ou graphe transactionnel (Beads/Dolt) pour des projets clients longs et multi-intervenants ?
5. **Méta-harness** (Omnigent, qm) : faut-il en adopter un ou en construire un minimal (Pi, Pydantic AI, Deep Agents), vu leur jeunesse (juin–juillet 2026) ?
6. **Decision models** (Jev) pour le routage et la compaction : gain réel sur une boucle de projet ? À croiser avec le chercheur « économie / routage ».
7. **Mesure multi-CLI** : comment homogénéiser tokens et coûts entre Claude Code (OTel), Codex et OpenCode (logs et ccusage, estimations LiteLLM) sans biais de comparaison ?
8. **Critiques du SDD à intégrer** (Böckeler/Thoughtworks, Marmelab) : à récupérer, car elles n'étaient pas accessibles pendant cette collecte.
