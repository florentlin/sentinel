# Coordination multi-rôles d'agents IA sur un projet : conscience partagée de l'avancement vs. isolation et optimisation du contexte de chaque agent

*Collecte A1 — 2026-09-23. Périmètre : mécanismes et preuves (le catalogue d'outils est traité par un autre chercheur).*
*Types de sources : `[peer-reviewed]`, `[preprint]`, `[benchmark]`, `[official docs]`, `[vendor blog]`, `[community]`. « (chiffre vendeur) » = métrique auto-déclarée, non répliquée. « (via extrait) » = page inaccessible depuis l'environnement de collecte (proxy bloquant arxiv.org, huggingface.co, openreview.net, cognition.ai/.com, cursor.com, research.google, developers.openai.com, simonwillison.net) : contenu lu via extraits de moteur de recherche, README GitHub ou miroir → à re-vérifier sur la source primaire avant citation dans le papier. Budget de recherche web épuisé en fin de collecte.*

## Q1. Quelles architectures multi-agents existent et que disent les données empiriques sur leur performance, leur coût et leurs modes d'échec ?

### Takeaway
Les données 2025-2026 convergent. Le multi-agent paie sur les tâches parallélisables et orientées lecture (recherche, revue, exploration), au prix de 3 à 15× plus de tokens. Il dégrade les tâches séquentielles et couplées en écriture : −39 à −70 % en planification séquentielle, −30 % quand deux agents codent en pair-à-pair. Ce qui tient en production est hiérarchique et peu profond : planner/orchestrateur → workers isolés qui ne se parlent pas, un seul « écrivain » par zone, une vérification séparée. Pair-à-pair plat, blackboard et pipelines de rôles n'ont pas de preuve solide en génie logiciel.

### Cited Findings

**Comparaison contrôlée d'architectures**
- Kim et al. comparent un agent seul à 4 topologies MAS : *independent* (parallèle sans communication), *centralized* (orchestrateur), *decentralized* (pair-à-pair) et *hybrid*. L'évaluation porte sur 6 benchmarks (BrowseComp-Plus, PlanCraft, SWE-bench Verified, Terminal-Bench, Workbench, Finance Agent) avec GPT-5, Gemini 2.x et Claude Sonnet — [agent-scaling (README), Kim et al., Google Research / MIT Media Lab, 2025-12](https://github.com/ybkim95/agent-scaling) `[preprint]`.
- Résultats — [Towards a Science of Scaling Agent Systems, arXiv 2512.08296, déc. 2025](https://arxiv.org/abs/2512.08296) (via extrait) `[preprint]` :
  - centralisé : +80,9 % sur les tâches parallélisables (raisonnement financier) ;
  - décentralisé : meilleur en navigation web dynamique (+9,2 % vs +0,2 %) ;
  - **toutes** les variantes MAS dégradent le raisonnement séquentiel de 39 à 70 % ;
  - amplification des erreurs : 17,2× pour des agents indépendants vs 4,4× avec coordination centralisée ;
  - un modèle prédictif (efficacité, overhead, amplification d'erreurs, redondance) atteint R² = 0,513 en validation croisée et prédit la meilleure stratégie pour 87 % des configurations held-out.
- Statut contradictoire : un extrait annonce une publication dans *Nature Machine Intelligence* sous le titre « Beyond more agents: quantifying when multi-agent collaboration benefits large language model agents ». Le README indique « under revision » — [README](https://github.com/ybkim95/agent-scaling) vs [Google Research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (via extrait).

**Orchestrateur/workers**
- Système de recherche Anthropic — [How we built our multi-agent research system, Hadfield et al., Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]` :
  - un lead (Claude Opus 4) planifie, lance 3–5 subagents (Sonnet 4) en parallèle, puis un citation agent ;
  - +90,2 % vs Opus 4 mono-agent sur une éval interne (chiffre vendeur) ;
  - ~15× les tokens d'un chat (un agent seul : ~4×) ; l'usage de tokens explique 80 % de la variance de performance sur BrowseComp ;
  - règles d'effort explicites : requête simple = 1 agent et 3–10 appels ; comparaison = 2–4 subagents ; tâche complexe = 10+.
- Même source, mauvais candidats : tâches où tous les agents doivent partager le même contexte, tâches à fortes dépendances, « most coding tasks » (moins de sous-tâches vraiment parallèles qu'en recherche), coordination en temps réel. L'exécution synchrone (le lead attend tous ses subagents) est un goulot, mais l'asynchrone pose des problèmes de cohérence d'état et de propagation d'erreurs.
- Guidance Anthropic 2026 — [When to use multi-agent systems (and when not to), Cara Phillips et al., Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]` :
  - le multi-agent ne bat l'agent seul que dans 3 cas : contexte pollué par des sous-tâches, tâches parallélisables, spécialisation (p. ex. >20 outils ou domaines d'outils disjoints) ;
  - « 3–10× more tokens than single-agent approaches for equivalent tasks » ;
  - des équipes passent des mois sur un MAS avant de découvrir qu'un meilleur prompt mono-agent suffit.
- L'écart 15× vs 3–10× vient de bases différentes (vs un chat en 2025, vs un agent seul en 2026) : ce n'est pas une contradiction.

**Agent unique / single writer**
- Cognition 2025 — [Don't Build Multi-Agents, Walden Yan, Cognition, 2025-06-12](https://cognition.ai/blog/dont-build-multi-agents) `[vendor blog]` (page bloquée ; formulations de la version publique, non re-vérifiées mot à mot) :
  - deux principes : « Share context, and share full agent traces, not just individual messages » et « Actions carry implicit decisions, and conflicting decisions carry bad results » ;
  - exemple Flappy Bird : deux sous-agents produisent un décor et un oiseau de styles incompatibles ;
  - recommandation : un agent linéaire mono-thread, plus un modèle de compression pour les tâches très longues.
- Cognition 2026 révise sans se rétracter — [Multi-Agents: What's Actually Working, Walden Yan, Cognition, 2026-04-22](https://cognition.com/blog/multi-agents-working) (via extrait) `[vendor blog]` :
  - ce qui marche : « multiple agents contribute intelligence to a task while writes stay single-threaded » ;
  - 3 patterns : *Code-Review-Loop* ; *Smart Friend* (un modèle frontier consulté par un agent primaire) ; *map-reduce-and-manage* (le manager découpe, les enfants exécutent, le manager synthétise) ;
  - Devin Review, une boucle générateur/vérificateur à contexte propre sur les PR de Devin, trouve ~2 bugs par PR, dont ~58 % sévères (chiffre vendeur).

**Hiérarchique massivement parallèle vs plat**
- Cursor — [Scaling long-running autonomous coding, Wilson Lin, Cursor, janv. 2026](https://cursor.com/blog/scaling-agents) (via extrait ; relayé par [Simon Willison, 2026-01-19](https://simonwillison.net/2026/Jan/19/scaling-long-running-autonomous-coding/)) `[vendor blog]` :
  - coordination plate par fichier partagé + locks : locks gardés trop longtemps ou jamais relâchés ; « twenty agents slowing down to the effective throughput of two or three » ;
  - optimistic concurrency control ensuite : agents « risk-averse », qui font de petits changements sûrs ; personne ne prend les problèmes durs ni l'implémentation de bout en bout ; le travail tourne en rond (churn) ;
  - architecture retenue : des planners (récursifs, avec sub-planners) créent les tâches ; des workers les exécutent sans se coordonner entre eux et poussent leurs changements ; un judge décide de continuer ; chaque cycle repart à neuf pour contrer dérive et tunnel vision ;
  - résultats (chiffres vendeur) : un navigateur web from scratch en ~1 semaine (>1 M LOC, ~1 000 fichiers) ; une migration Solid→React en 3+ semaines (+266K/−193K) ;
  - GPT-5.2 jugé meilleur pour l'autonomie longue (moins de dérive).
- Au pic, environ 2 000 agents simultanés et des milliers de commits par heure pendant une semaine (chiffre vendeur) — [Wilson Lin on FastRender, Simon Willison, 2026-01-23](https://simonwillison.net/2026/Jan/23/fastrender/) (via extrait) `[community]`.
- Compilateur C d'Anthropic — [Building a C compiler…, Nicholas Carlini, Anthropic, 2026-02-05](https://www.anthropic.com/engineering/building-c-compiler) `[vendor blog]` :
  - 16 Claude en parallèle, **sans orchestrateur** : chacun choisit sa tâche, clone un dépôt upstream et pousse ;
  - des lock files dans `current_tasks/` évitent le travail dupliqué ; « Merge conflicts are frequent, but Claude is smart enough to figure that out » ;
  - ~2 000 sessions en 2 semaines, ~20 000 $ d'API, 2 Md tokens en entrée et 140 M en sortie (chiffres vendeur) ;
  - résultat : ~100 000 lignes de Rust qui compilent Linux 6.9 (x86, ARM, RISC-V) ;
  - sur la tâche monolithique « compiler le noyau », tous les agents butent sur le même bug et le parallélisme tombe à zéro ; correctif : GCC comme oracle pour répartir le débogage fichier par fichier.

**Pair-à-pair**
- CooperBench place deux agents pairs dans le même dépôt, chacun avec une feature implémentable seule mais potentiellement conflictuelle ; communication (Redis) et git sont optionnels. Résultat : une « curse of coordination », −30 % de succès en moyenne vs un agent seul qui fait les deux features — [CooperBench: Why Coding Agents Cannot be Your Teammates Yet, Khatua, Zhu et al. (Stanford, SAP Labs), arXiv 2601.13295, janv. 2026](https://arxiv.org/abs/2601.13295) (via extrait) `[benchmark]`.
- La version README diffère : 652 tâches (vs 600), ~25 % de succès en coopération, soit ≈ −50 % vs solo, et un 3e réglage « Team » (lead + task list + scratchpad partagés). Les chiffres dépendent donc de la version — [README](https://github.com/cooperbench/CooperBench).

**Rôles séparés**
- TeamBench — [TeamBench: Evaluating Agent Coordination under Enforced Role Separation, arXiv 2605.07073, mai 2026](https://arxiv.org/abs/2605.07073) (via extrait) ; [README](https://github.com/ybkim95/TeamBench) `[benchmark]` :
  - trois rôles : Planner (lit la spec, n'édite pas), Executor (édite, ne lit pas toute la spec), Verifier (lit spec et workspace en lecture seule, certifie) ;
  - séparation imposée par des conteneurs Docker aux montages disjoints ; 851 templates, 931 instances ;
  - les pass rates sont statistiquement identiques avec une séparation « prompt-only » et une séparation imposée par l'OS, mais le Verifier tente 3,6× plus souvent d'éditer le code de l'Executor en prompt-only ;
  - les Verifiers approuvent 49 % des soumissions qui échouent au grader déterministe ; retirer le Verifier **améliore** le score partiel moyen ;
  - l'équipe aide quand l'agent seul peine, et nuit quand il réussit déjà.
- Anthropic : « Agents specialized by software development role (planner, implementer, tester, reviewer) spent more tokens on coordination than on actual work ». Règle : « divide work by what context it requires, not by what kind of work it is ». Exception : le *verification subagent*, car « verification requires minimal context transfer by nature » — [Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]`.
- Contre-point historique : MetaGPT (rôles PM/Architect/Engineer/QA + SOP) rapportait 85,9 % / 87,7 % Pass@1 sur HumanEval/MBPP et une exécutabilité de 3,75 vs 2,25 pour ChatDev (échelle 1–4). Ces résultats datent des modèles de 2023, face à des baselines faibles — [MetaGPT, Hong et al., ICLR 2024 (oral)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6507b115562bb0a305f1958ccc87355a-Abstract-Conference.html) (via extrait) `[peer-reviewed]`.

**Blackboard et pub/sub**
- MetaGPT utilise un message pool partagé en publish-subscribe : chaque rôle s'abonne à des types d'actions amont et n'agit qu'à l'arrivée d'un message correspondant — même source.
- Blackboard où des agents de rôles variés partagent toute l'information : performance compétitive vs les MAS statiques et dynamiques de l'état de l'art, avec moins de tokens — [Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture, arXiv 2507.01701, juil. 2025](https://arxiv.org/abs/2507.01701) (via extrait) `[preprint]`.
- Blackboard « par annonce » : un agent publie une requête, et les agents qui surveillent le tableau décident eux-mêmes s'ils peuvent contribuer (vs un master–slave qui assigne). Présenté comme « scalable and generalizable » — [LLM-Based Multi-Agent Blackboard System for Information Discovery in Data Science, arXiv 2510.01285, oct. 2025](https://arxiv.org/abs/2510.01285) (via extrait) `[preprint]`.

**Event log** : on le trouve au niveau des plateformes. Claude Managed Agents donne à chaque agent un « session thread », « a context-isolated event stream » ; Gas Town journalise en `.events.jsonl` (cf. Q3). Aucune étude comparative trouvée.

**Taxonomie des échecs (MAST)**
- MAST identifie 14 modes d'échec en 3 catégories, sur 7 frameworks dont ChatDev, MetaGPT et Magentic-One, avec κ = 0,88 — [Why Do Multi-Agent LLM Systems Fail?, Cemri et al., UC Berkeley, arXiv 2503.13657 / NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121528) (pourcentages via [synthèse Augment Code](https://www.augmentcode.com/guides/why-multi-agent-llm-systems-fail-and-how-to-fix-them)) `[peer-reviewed]` :
  - Specification Issues : 41,77 % ;
  - Inter-Agent Misalignment : 36,94 % ;
  - Task Verification : 21,30 %.
- Incohérences à noter :
  - >1 000 traces annotées selon le README vs 1 642 selon une synthèse — [README MAST](https://github.com/multi-agent-systems-failure-taxonomy/MAST) ;
  - les sous-catégories de vérification citées (6,2 + 8,2 + 9,1 = 23,5 %) ne font pas 21,30 % ;
  - le titre « 79 % of multi-agent failures are specification problems » additionne en fait Specification et Misalignment — [Forkast](https://forkast.news/79-of-multi-agent-failures-are-specification-problems-and-the-new-protocol-stack-isnt-solving-that-layer/) `[community]`.

### Inferences
- Deux axes prédisent le gain : lecture vs écriture, et parallélisable vs séquentiel.
  - Lecture × parallélisable (recherche, revue, hypothèses concurrentes) : multi-agent rentable.
  - Écriture × couplé (le code d'un même module) : un seul écrivain ; les autres agents apportent de l'« intelligence » (revue, conseil) sans agir.
- Carlini (plat, 16 agents, succès) et Cursor (plat, 20 agents, échec) ne se contredisent pas. Chez Carlini, une suite de tests et un oracle (GCC) découpaient le travail de l'extérieur ; chez Cursor, les agents devaient négocier la responsabilité via un état partagé. Le plat marche quand un oracle externe partitionne le travail.
- Convergence architecturale 2026 : hiérarchie peu profonde + isolation + vérification. On la retrouve dans les planners/workers/judge de Cursor, le map-reduce-and-manage de Cognition, la délégation à un niveau de Managed Agents et le `max_depth` = 1 par défaut de Codex.
- Pour des projets multi-rôles en agence, les rôles valent plus comme **lentilles de vérification** (QA, revue sécurité, critique de design, à contexte propre) que comme **étapes de pipeline** qui se passent le travail (TeamBench, Anthropic 2026, MAST).

### Gaps
- Pas de comparaison contrôlée blackboard / pub-sub / event log vs orchestrateur sur des tâches de génie logiciel. Chiffres exacts de 2510.01285 non vérifiés.
- Seuil de « capability saturation » de Kim et al. (~45 % de réussite mono-agent au-delà duquel la coordination n'apporte plus rien) : cité de mémoire, non re-vérifié.
- Qualité réelle des productions de Cursor (le navigateur) non évaluée indépendamment dans les sources consultées.
- Résultats du réglage « Team » de CooperBench non trouvés. *Who&When* (attribution automatique des échecs, ICML 2025) non consulté.

## Q2. Comment partager l'état sans partager tout le contexte, et quelles preuves d'efficacité ?

### Takeaway
Motif dominant : isoler les contextes et partager des artefacts. Chaque agent reçoit une tâche et des références légères (chemins, IDs), puis rend un résumé compact (~1–2 k tokens). L'état durable vit hors contexte, dans des artefacts structurés : task graph avec dépendances et claims, progress file, feature list JSON, historique git. Les vues filtrées par rôle existent en recherche (subscriptions MetaGPT, Collaborative Memory, scoped handoffs d'ADK), mais aucune évaluation en génie logiciel multi-rôles n'a été trouvée. Seul benchmark contrôlé (CooperBench) : plus de communication réduit les conflits de merge sans améliorer le succès.

### Cited Findings

**Handoffs et résumés**
- Anthropic, context engineering — [Effective context engineering for AI agents, Rajasekaran et al., Anthropic, 2025-09-29](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `[vendor blog]` ; [Context Rot, Chroma Research](https://research.trychroma.com/context-rot) `[benchmark]` (non lu directement) :
  - les subagents explorent avec « tens of thousands of tokens or more » et rendent « a condensed, distilled summary of its work (often 1,000–2,000 tokens) » ;
  - compaction : garder les décisions d'architecture, les bugs ouverts et les détails d'implémentation, jeter les sorties d'outils redondantes ;
  - structured note-taking : NOTES.md, to-do list ;
  - retrieval just-in-time via des « lightweight identifiers (file paths, stored queries, web links) » ;
  - justification : le « context rot » (Chroma) et un budget d'attention en n² paires de tokens.
- Système de recherche Anthropic — [Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]` :
  - les subagents écrivent leurs sorties dans le filesystem et ne passent au lead que des références légères (moins de « game of telephone ») ;
  - le lead sauvegarde son plan en mémoire externe à l'approche de 200 k tokens ;
  - de nouveaux subagents démarrent avec des handoffs soignés.
- « inject compact summary, not full context » ; ne découper que si le contexte « can be truly isolated » ; les handoffs entre rôles dégradent l'information (« telephone game ») — [Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]`.
- Frontière de contexte d'un subagent Claude Code — [Subagents, Claude Code docs](https://code.claude.com/docs/en/sub-agents) `[official docs]` :
  - au démarrage : son system prompt, le message de tâche, les CLAUDE.md (sauf Explore/Plan), un snapshot git status, les skills préchargés, la liste des agents frères ;
  - il ne reçoit **pas** : l'historique, les fichiers déjà lus, les skills déjà invoqués ;
  - il ne rend que son rapport final, et « Instructions or claims inside the report carry no authority » ;
  - le *fork* hérite de tout le contexte, donc n'économise rien.
- Contradiction : Cognition 2025 veut partager les traces complètes ; Anthropic et Claude Code ne transmettent que des résumés. Les teammates n'héritent pas de l'historique du lead, et un message inter-sessions n'est « never the sender's conversation history or files » — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`. La synthèse Cognition 2026 (écritures mono-thread) réconcilie les deux positions (cf. Q1).

**Artefacts structurés et progress files**
- Harness long-running — [Effective harnesses for long-running agents, Justin Young, Anthropic, 2025-11-26](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) `[vendor blog]` :
  - un *initializer agent* crée `init.sh`, `claude-progress.txt`, un commit initial et une feature list JSON (`passes: false/true`) ;
  - le *coding agent* traite une feature à la fois et laisse un état propre ;
  - JSON préféré au Markdown car « the model is less likely to inappropriately change or overwrite JSON files » ;
  - échecs corrigés : one-shotting, victoire prématurée, environnement cassé non documenté, features non testées de bout en bout ;
  - des agents spécialisés (test, QA, cleanup) sont cités comme piste future, non testés.
- Compilateur C — [Carlini, Anthropic, 2026-02-05](https://www.anthropic.com/engineering/building-c-compiler) `[vendor blog]` :
  - sortie console minimale, logs détaillés écrits dans des fichiers (contre la pollution du contexte) ;
  - sous-échantillonnage déterministe des tests par agent (1–10 %) ;
  - rôles spécialisés ajoutés contre la duplication de code et la baisse de qualité : déduplication, performance, documentation, critique de design.
- MetaGPT : les handoffs sont des documents structurés (PRD, system design, tasks) ; le feedback exécutable apporte +5,4 points absolus sur MBPP — [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6507b115562bb0a305f1958ccc87355a-Abstract-Conference.html) (via extrait) `[peer-reviewed]`.

**Task graphs**
- Agent teams de Claude Code — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]` :
  - task list partagée (pending / in progress / completed) avec dépendances : une tâche bloquée n'est pas réclamable, et se débloque automatiquement ;
  - le claim est protégé par file locking ; recommandation de 5–6 tâches par teammate ;
  - stockage local dans `~/.claude/tasks/{team}/` ;
  - limite connue : « Task status can lag ». Un teammate oublie de clore une tâche et ses dépendantes restent bloquées.
- Beads — [Beads README](https://github.com/steveyegge/beads) `[community]` :
  - graphe de dépendances versionné, backend Dolt ; l'export `.beads/issues.jsonl` est « not the source of truth » ;
  - types de liens `blocks`, `parent-child`, `relates-to`, `duplicates`, `supersedes`, `replies-to` ;
  - `bd ready` (tâches sans bloqueur), `--claim` atomique, IDs hashés contre les collisions de merge, type « message » avec threads ;
  - « semantic memory decay » qui résume les tâches fermées ;
  - promesse : remplacer les plans markdown et en finir avec l'« agent amnesia » (affirmations, sans évaluation).
- Gas Town : convoys (lots de beads suivis), molecules (workflows TOML), hooks (worktrees git persistants par agent), mail injecté au démarrage, et `gt seance` pour interroger la session d'un prédécesseur via ses logs `.events.jsonl` — [Gas Town README](https://github.com/steveyegge/gastown) `[community]`.

**Vues filtrées par rôle (projections)**
- MetaGPT : l'abonnement par rôle limite ce que chaque agent lit (cf. Q1).
- Collaborative Memory — [Collaborative Memory, arXiv 2505.18279, mai 2025](https://arxiv.org/abs/2505.18279) (via extrait) `[preprint]` :
  - mémoire à deux tiers, privée et partagée ;
  - contrôles d'accès asymétriques et évolutifs, encodés en graphes bipartites utilisateur–agent–ressource ;
  - des read policies « project existing memory fragments into filtered transformed views » ; des write policies décident de la rétention et du partage.
- Google ADK : le contexte de travail est « a compiled view over a richer stateful system ». Sessions, mémoire et artefacts sont les sources ; des processors forment le pipeline de compilation ; des « scoped multi-agent handoffs » limitent ce que voit chaque sous-agent — [Architecting efficient context-aware multi-agent framework for production, Google Developers Blog, ~déc. 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (via extrait ; date estimée) `[vendor blog]`.
- G-Memory : hiérarchie de trois graphes (insight, query, interaction) inspirée de la théorie de la mémoire organisationnelle ; la traversée bidirectionnelle récupère des insights génériques et des trajectoires condensées — [arXiv 2506.07398, juin 2025](https://arxiv.org/abs/2506.07398) (via extrait) `[preprint]`. Voir aussi MIRIX — [arXiv 2507.07957](https://arxiv.org/abs/2507.07957) `[preprint]`.
- Vision « architecture des ordinateurs » : hiérarchie I/O–cache–mémoire pour la mémoire multi-agents ; deux manques de protocole, le partage de cache entre agents et le contrôle d'accès structuré — [Multi-Agent Memory from a Computer Architecture Perspective, arXiv 2603.10062, mars 2026](https://arxiv.org/abs/2603.10062) (via extrait) `[preprint]`. Titre connexe non lu : [Governed Shared Memory for Multi-Agent LLM Systems, arXiv 2606.24535](https://arxiv.org/abs/2606.24535).
- Mémoire par rôle dans Claude Code : le champ `memory` d'un subagent (portée user / project / local) injecte les 200 premières lignes (25 KB max) de son `MEMORY.md` — [Subagents docs](https://code.claude.com/docs/en/sub-agents) `[official docs]`.

**Volume de communication**
- CooperBench : jusqu'à 20 % du budget part en communication ; cela réduit les conflits de merge sans améliorer le succès — [README CooperBench](https://github.com/cooperbench/CooperBench) `[benchmark]`.
- Claude Code n'offre pas de broadcast (« To reach everyone, send one message per recipient »). Quand un teammate termine, une idle notification contenant sa réponse finale part vers le lead — [Agent teams docs](https://code.claude.com/docs/en/agent-teams). Les messages inter-sessions sont en texte seul, limités en débit et dédupliqués, avec une file de 50 messages au plus — [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`.

### Inferences
- La conscience partagée de l'avancement tient mieux dans un état externe structuré (task graph + statuts + claims + git) que dans le dialogue. Chaque contexte n'en reçoit qu'une projection.
- Mieux vaut dériver le statut de signaux vérifiables (tests verts, PR mergée, `passes: true` après test) que de l'auto-déclaration. Trois constats le justifient : les statuts traînent (Claude Code), les engagements ne sont pas tenus (CooperBench), les vérificateurs LLM sont complaisants (TeamBench).
- Formats : JSON ou schéma typé pour l'état machine (le modèle le réécrit moins), prose courte pour les décisions, références plutôt que copies.
- Une vue par rôle est une hypothèse plausible, construite sur des briques existantes, mais **non démontrée** : piste pour le POC. Exemples : PM = statut et risques ; dev = tâche, interfaces et décisions applicables ; QA = critères d'acceptation.

### Gaps
- Aucune évaluation empirique trouvée pour les ADRs, les tickets ou les vues filtrées par rôle dans des MAS de génie logiciel. Aucune mesure de l'effet de Beads.
- Task Master, ccpm, Spec Kit, BMAD et les issues GitHub comme task graph n'ont pas été examinés ici (catalogue outils) ; aucune évaluation indépendante vue.
- Taille et format optimaux d'un résumé de handoff : seule existe l'heuristique d'Anthropic (1–2 k tokens).

## Q3. Quelles primitives natives les plateformes offrent-elles (état 2026-09) et comment gèrent-elles communication inter-agents et frontières de contexte ?

### Takeaway
Toutes les plateformes livrent des subagents en étoile (hub-and-spoke) : contexte isolé, retour d'un résumé. La messagerie entre pairs et les task lists partagées existent, mais restent expérimentales ou bridées : agent teams de Claude Code toujours expérimental, `max_depth` = 1 par défaut dans Codex, délégation sur un seul niveau dans Claude Managed Agents. L'isolation des fichiers passe par les git worktrees, activés par défaut dans Codex depuis sept. 2026. A2A v1.0 (mars 2026) standardise la communication entre agents de vendeurs différents et les traite comme opaques (aucune mémoire partagée).

### Cited Findings
- **Claude Code, panorama officiel** — [Run agents in parallel, Claude Code docs (consulté 2026-09-23)](https://code.claude.com/docs/en/agents) `[official docs]`. Cinq modes :
  - subagents ;
  - agent view (`claude agents`, research preview) ;
  - agent teams (expérimental, désactivé par défaut) ;
  - projects (public beta Pro/Max) : threads cloud parallèles qui partagent dépôts, instructions et mémoire du projet ;
  - dynamic workflows : un script lance de nombreux subagents et recoupe leurs résultats.

  S'y ajoutent les worktrees, le cross-session messaging et `/batch` (5 à 30 subagents isolés en worktrees, une PR chacun). « Agent teams don't isolate teammates in worktrees » : il faut partitionner les fichiers à la main.
- **Claude Code, subagents** — [Subagents docs](https://code.claude.com/docs/en/sub-agents) `[official docs]` :
  - frontière de contexte décrite en Q2 ;
  - imbrication jusqu'à 3 niveaux (configurable), 20 subagents concurrents par défaut ;
  - un subagent nommé est adressable via `SendMessage`, donc les subagents peuvent se parler ;
  - reprise avec l'historique complet ; `isolation: worktree` ;
  - outils, modèle, hooks et mémoire définis par subagent.
- **Claude Code, agent teams** — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]` :
  - composants : lead, teammates, task list partagée, mailbox (un fichier JSON par agent sous `~/.claude/teams/{team}/inboxes/`) ;
  - chaque teammate charge CLAUDE.md, MCP, les skills et le prompt de spawn, mais pas l'historique du lead ;
  - livraison automatique des messages ;
  - hooks `TeammateIdle` / `TaskCreated` / `TaskCompleted` : un exit 2 bloque l'action et renvoie un feedback ;
  - limites : pas de reprise des teammates in-process, une seule équipe par session, pas d'équipes imbriquées, lead fixe ;
  - conseils : 3–5 teammates (« Three focused teammates often outperform five scattered ones ») ; commencer par de la recherche ou de la revue, sans écriture de code.
- **Claude Code, cross-session messaging** (v2.1.224+) — [Cross-session messaging docs](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]` :
  - `ListAgents` + `SendMessage` entre sessions indépendantes : socket local sur la même machine, Remote Control pour les autres machines et le cloud ;
  - texte seul, lu entre deux appels d'outil ;
  - un message n'est jamais un consentement, ne peut pas modifier la configuration et ne fait exécuter aucune commande ;
  - politique d'entrée `accept` / `hold` / `refuse` ; taille max ~1 M de caractères ; protections anti-boucle.
- **Claude Managed Agents** (API, beta `managed-agents-2026-04-01`) — [Multiagent orchestration, Claude Platform docs](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) `[official docs]` :
  - un coordinateur et un roster d'agents ;
  - sandbox, filesystem et credentials partagés, mais chaque agent tourne dans son propre « session thread » (flux d'événements à contexte isolé, persistant) : « Tools, MCP servers, and context are not shared » ;
  - délégation sur un seul niveau, ≤ 20 agents uniques au roster, ≤ 25 threads concurrents ;
  - une entrée « advisor » : un modèle consulté en cours de tour.
- **Codex** — [Codex docs « Subagents » (miroir)](https://doc.jarvisuni.com/openai/codex/subagents) (via extrait ; developers.openai.com bloqué) `[official docs, indirect]` ; [Use subagents and custom agents in Codex, Simon Willison, 2026-03-16](https://simonwillison.net/2026/Mar/16/codex-subagents/) `[community]` :
  - subagents lancés seulement à la demande explicite de l'utilisateur ;
  - agents intégrés `default`, `worker` (exécution) et `explorer` (lecture) ;
  - outils `spawn_agent`, `followup_task`, `send_message` ; chemins hiérarchiques (`/root/reviewer/tester`) ;
  - par défaut, `agents.max_threads` = 6 et `agents.max_depth` = 1.

  Un extrait affirme aussi « no fixed limit on tree depth », probablement à propos du guide multi-agent de l'API Responses : contradiction à lever.
- **Codex, releases** — [openai/codex releases](https://github.com/openai/codex/releases/tag/rust-v0.156.0) `[official docs]` :
  - rust-v0.156.0 (22 sept. ; GitHub n'affiche pas l'année, cohérent avec 2026) : « multi-agent V2 tools », « Move V2 agent message delivery into `AgentControl` », « Allow subagents to request MCP elicitation input », un « agent command center » (tâches, estimation de tokens), et « worktree support is now enabled by default » ;
  - rust-v0.154.0 (≈ 9 sept.) : worktrees expérimentaux via `--worktree` / `/worktree`.
- **OpenCode** — [agents.mdx, OpenCode docs](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/agents.mdx) `[official docs]` :
  - agents *primary* (Build, Plan ; Tab pour basculer) et *subagents* (General, Explore, Scout ; appelés automatiquement selon leur description, ou par @mention) ;
  - chaque subagent crée une session enfant, navigable depuis le parent ; sans réglage, il hérite du modèle du primary ;
  - agents système cachés pour la compaction, les titres et les résumés ;
  - permissions par agent (`tools` est déprécié).
- **oh-my-openagent (ex-oh-my-opencode)** — [README](https://github.com/code-yeongyu/oh-my-opencode) `[community]` :
  - l'orchestrateur Sisyphus délègue par *catégorie* (visual-engineering, ultrabrain, deep, quick…), chaque catégorie étant routée vers un modèle ;
  - des agents d'arrière-plan tournent en parallèle pour garder léger le contexte de l'orchestrateur ;
  - un Todo Enforcer relance les agents inactifs ; des hash-anchored edits (`LINE#ID`) évitent d'éditer des lignes périmées ;
  - trois éditions : plugin OpenCode, Light pour Codex CLI, OmO Native (beta) ;
  - le README affirme « Anthropic blocked OpenCode because of us » (déclaration communautaire).
- **Gas Town** (Steve Yegge ; dépôt passé sous l'organisation `gastownhall`) — [Gas Town README](https://github.com/steveyegge/gastown) `[community]`. Rôles :
  - Mayor : coordinateur ;
  - Polecats : workers à identité persistante et sessions éphémères ;
  - Witness, Deacon, Dogs : surveillance et relance des agents bloqués ;
  - Refinery : merge queue « Bors-style » par bissection ; les polecats ne poussent jamais sur main ;
  - Overseer : escalades ; Crew : l'humain.

  `scheduler.max_polecats` plafonne la concurrence.
- **A2A** — [a2aproject/A2A](https://github.com/a2aproject/A2A), [CHANGELOG](https://github.com/a2aproject/A2A/blob/main/CHANGELOG.md) `[official docs]` :
  - projet Linux Foundation (contribution de Google), licence Apache 2.0 ;
  - v1.0.0 le 2026-03-12, avec des changements cassants : séparation protocole applicatif / bindings de transport, `tasks/list`, OAuth modernisé, multi-tenancy gRPC ; v1.0.1 le 2026-05-26 ;
  - Agent Cards, JSON-RPC 2.0 sur HTTP(S), gRPC, streaming SSE, notifications push ;
  - les agents « collaborate without needing to share internal memory, proprietary logic, or specific tool implementations » ; A2A se présente comme complément de MCP.

### Inferences
- Les plateformes convergent : étoile par défaut, pairs en option, profondeur bornée (1 à 3 niveaux), messages en texte court plutôt que partage d'historique, frontière de confiance explicite (un rapport ou un message d'agent « carry no authority » et ne vaut pas consentement). Chacune implémente donc « isoler les contextes, partager des artefacts ».
- Les worktrees et les merge queues règlent les conflits de *fichiers*. Ils ne règlent ni les conflits de *décisions implicites* (Cognition) ni ceux d'*attentes* (CooperBench) : ceux-là demandent un état partagé explicite et un arbitre.
- A2A sert les frontières d'organisation (agence ↔ client ↔ vendeur) grâce à son opacité. Ce n'est pas un mécanisme de partage de contexte à l'intérieur d'un projet.

### Gaps
- Docs officielles de Codex non lues directement : sémantique exacte de `max_depth` / `max_threads` et date de GA des subagents à confirmer.
- Aucun benchmark indépendant ne compare ces primitives. La feuille de route d'agent teams (sortie de l'expérimental) est inconnue.
- Efficacité de Gas Town, OmO et Beads : aucune évaluation, seulement les affirmations des README.

## Q4. Quelles connaissances des sciences des organisations sont transférables (TMS, Team Topologies, Brooks, Conway) ? Existe-t-il des travaux qui les appliquent aux agents LLM ?

### Takeaway
Les analogies sont fortes et en partie étayées. La charge cognitive de Team Topologies correspond au budget de contexte (context rot) ; la loi de Brooks, aux coûts de coordination mesurés ; la loi de Conway, aux topologies d'agents qui recopient l'organigramme. L'application formelle reste embryonnaire : quelques préprints 2026 sur la mémoire transactive (MATM, LLMA-Mem) et G-Memory, fondé sur la théorie de la mémoire organisationnelle. Team Topologies, Brooks et Conway ne sont traités que dans des blogs praticiens.

### Cited Findings
- Fondation : la mémoire transactive (TMS) est un système de groupe qui combine les mémoires individuelles et un annuaire partagé de « qui sait quoi » — [Wegner, « Transactive Memory: A Contemporary Analysis of the Group Mind », in *Theories of Group Behavior*, Springer, 1987](https://doi.org/10.1007/978-1-4612-4634-3_9) `[peer-reviewed]` (fondateur, non re-consulté).
- MATM : des agents « producteurs » versent leurs trajectoires dans un dépôt partagé, où des agents « consommateurs » puisent. Résultat : meilleure performance en aval et moins d'étapes d'interaction, sans coordination ni entraînement conjoint — [Multi-Agent Transactive Memory, arXiv 2606.19911, juin 2026](https://arxiv.org/abs/2606.19911) (via extrait) `[preprint]`.
- LLMA-Mem combine mémoire épisodique, procédurale et transactive ; la mémoire transactive modélise les capacités des agents et les patterns de coordination. Titre : « Scaling Teams or Scaling Time? » — [arXiv 2604.03295, avr. 2026](https://arxiv.org/abs/2604.03295) (via extrait) `[preprint]`.
- Annuaires « qui sait quoi » natifs : Agent Cards A2A (cf. Q3), tableau `members` de la config d'équipe lisible par les teammates, liste des agents frères d'un subagent — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Subagents](https://code.claude.com/docs/en/sub-agents) `[official docs]`. S'y ajoute `gt seance` dans Gas Town (cf. Q3).
- Team Topologies définit 4 types d'équipes (stream-aligned, enabling, complicated-subsystem, platform) et 3 modes d'interaction (collaboration, X-as-a-Service, facilitating) ; la charge cognitive y est une contrainte de conception — [teamtopologies.com (Skelton & Pais, 2019)](https://teamtopologies.com/) `[community]`.
- Skelton présente TT comme une « infrastructure for agency » pour des équipes humaines, hybrides ou d'IA agentique à « bounded agency » — [Matthew Skelton](https://matthewskelton.com/blog/team-topologies-as-the-infrastructure-for-agency) (via extrait) `[community]`.
- Plusieurs praticiens assimilent la charge cognitive à la fenêtre de contexte et appliquent les modes d'interaction à l'orchestration d'agents, y compris aux agent teams de Claude. Ces analogies sont affirmées, non mesurées — [Hands-on Architects, 2026](https://handsonarchitects.com/blog/2026/team-topologies-ai-harness-cognitive-load/), [O. Wulveryck, 2026-06-24](https://blog.owulveryck.info/2026/06/24/who-does-what-team-topologies-for-the-agentic-platform.html), [E. Irwin, Medium](https://medium.com/@eric.irwin/borrowing-from-team-topologies-to-make-sense-of-claagent-teams-dd2fea7a0d23) (via extraits) `[community]`.
- Support empirique de l'analogie charge cognitive ↔ contexte : la performance se dégrade quand le contexte s'allonge (context rot), et l'attention est un budget limité — [Anthropic, 2025-09-29](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `[vendor blog]`.
- Brooks (coût de coordination), indices quantitatifs (cf. Q1) :
  - 20 agents → débit de 2–3 (Cursor) ;
  - −30 % en pair-à-pair (CooperBench) ;
  - −39 à −70 % sur les tâches séquentielles (Kim et al.) ;
  - tâche impartitionnable = parallélisme nul (Carlini) ;
  - doc Claude Code : « Token costs scale linearly », « Coordination overhead increases », « Diminishing returns » — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]`.
- Débat praticien sur Brooks (via extraits) `[community]` :
  - thèse : « we are not escaping Brooks' Law with agents » — [M. Demirbas, 2026-01](http://muratbuffalo.blogspot.com/2026/01/agentic-ai-and-mythical-agent-month.html) ; [W. McKinney, « The Mythical Agent-Month »](https://wesmckinney.com/blog/mythical-agent-month/) ;
  - contre-thèse : l'intégrité conceptuelle vient d'un seul esprit, et un builder assisté d'agents la préserve à moindre coût — [G. Juvin, 2026-05](https://medium.com/@gtnjuvin/how-agentic-builders-bend-brookss-law-5468d994e693).
- Conway : les topologies multi-agents copient par défaut l'organisation, silos et goulots compris. Le billet affirme, sans source, que les topologies pair-à-pair en group chat « failed to survive 2026 production deployments » — [Conway's Law Comes for Your Agent Fleet, TianPan, 2026-06-30](https://tianpan.co/blog/2026/06/30/conways-law-comes-for-your-agent-fleet) (via extrait) `[community]`. Loi originale — [Conway, « How Do Committees Invent? », *Datamation*, 1968](http://www.melconway.com/Home/Committees_Paper.html) `[peer-reviewed]` (fondateur).

### Inferences
- TMS → agents : l'annuaire (roster, Agent Card), la spécialisation (subagents à rôle) et la coordination (task graph + claims) existent déjà. La *crédibilité* (se fier à l'expertise d'autrui) correspond à la vérification, point faible mesuré (TeamBench). Comme les agents n'ont pas de mémoire entre sessions, la TMS doit être externalisée dans des artefacts.
- Modes d'interaction TT → primitives, une grille de conception testable :
  - X-as-a-Service ≈ subagent sous contrat (entrée = tâche, sortie = résumé) ;
  - collaboration ≈ agent teams (coûteux, à limiter dans le temps) ;
  - facilitating ≈ advisor / Smart Friend / reviewer.
- Brooks décrit une « Surgical Team » : un seul chirurgien écrit, l'équipe l'assiste. C'est le single writer + agents d'intelligence de Cognition 2026. La règle d'Anthropic, « découper par contexte, pas par type de travail », ressemble à une manœuvre de Conway inverse, qui va contre les pipelines calqués sur l'organigramme d'agence (PM → Archi → Dev → QA).

### Gaps
- Aucune étude revue par les pairs n'applique Team Topologies ou Conway aux agents LLM. La TMS n'apparaît que dans des préprints 2026 ; la TMS humain–agent en génie logiciel n'a pas été examinée.
- Non lus (titres seulement) : [High Volatility and Action Bias Distinguish LLMs from Humans in Group Coordination, arXiv 2604.02578](https://arxiv.org/abs/2604.02578) ; [article Frontiers 2026 sur IA et Team Topologies](https://www.frontiersin.org/journals/behavioral-neuroscience/articles/10.3389/fnbeh.2026.1820247/full).

## Q5. Quel rôle pour l'humain (validation, arbitrage, checkpoints), et quels modes d'échec connus ?

### Takeaway
Les échecs dominants sont sémantiques, pas techniques. Worktrees et merge queues règlent les conflits de fichiers. Restent les specs floues, les attentes erronées sur ce que font les autres, les engagements non tenus, la vérification complaisante (un verifier LLM approuve 49 % des soumissions en échec) et la dérive. L'humain est le plus efficace à quelques points rares et à forte valeur : co-planification initiale, arbitrage des décisions implicites, validation adossée à des critères exécutables. Les primitives natives n'imposent pas ces checkpoints par défaut : dans Claude Code, le lead approuve automatiquement le plan d'un teammate.

### Cited Findings

**Rôle de l'humain**
- Magentic-UI — [Magentic-UI, Mozannar et al., Microsoft Research, 2025-05-19](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent/) `[vendor blog]` :
  - mécanismes : co-planning (plan éditable avant exécution), co-tasking (pause, reprise en main), action guards (approbation des actions irréversibles), réutilisation de plans (~3× plus rapide) ;
  - GAIA : 30,3 % en autonome ; 51,9 % avec un utilisateur simulé disposant d'infos (+71 %) ; 42,6 % quand l'utilisateur simulé est un modèle plus fort ;
  - l'aide n'est demandée que dans 10 % des tâches (1,1 demande en moyenne) ;
  - réserve : ce sont des utilisateurs simulés, pas des humains.
- Agent teams de Claude Code — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]` :
  - « Claude Code approves the plan in the lead's session as soon as the request arrives, without the lead reviewing it » ;
  - les demandes de permission des teammates remontent dans la session du lead ;
  - « Letting a team run unattended for too long increases the risk of wasted effort » ;
  - le lead peut conclure trop tôt, ou implémenter lui-même au lieu d'attendre ses teammates ;
  - les hooks servent de quality gates.
- Confiance entre agents : un message d'agent n'est pas le consentement de l'utilisateur ; une approbation relayée est traitée comme non fiable ; un refus ne se contourne pas en passant par un autre agent — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`.
- Gas Town : l'humain est Crew dans l'organisation ; convoys `--notify` comme portes d'approbation, escalades jusqu'à l'Overseer, commandes nudge/handoff — [README](https://github.com/steveyegge/gastown) `[community]`.
- Les tests humains repèrent ce que les évaluations automatiques ratent : hallucinations, pannes, biais vers les fermes SEO — [Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]`. Chez Cognition, une revue agent-contre-agent précède l'ouverture de la PR par l'humain (Devin Review, cf. Q1).

**Modes d'échec (mécanisme → exemple sourcé)**
- *Dérive / tunnel vision* : redémarrages périodiques à neuf + judge ; le choix du modèle compte — [Cursor](https://cursor.com/blog/scaling-agents) (via extrait).
- *Victoire prématurée / one-shotting* — [harness Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Les agents vérificateurs ont aussi leur « early victory problem » sans exigence explicite (« You MUST run the complete test suite ») — [Claude blog 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them).
- *Travail dupliqué* : des descriptions de tâche vagues envoient plusieurs subagents sur le même sujet, et 50 subagents sont lancés pour une requête simple — [Anthropic 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) ; tous les agents butent sur le même bug — [Carlini](https://www.anthropic.com/engineering/building-c-compiler).
- *Conflits d'édition* : « Two teammates editing the same file leads to overwrites » — [Agent teams docs](https://code.claude.com/docs/en/agent-teams). Conflits de merge fréquents (Carlini) ; merge queue par bissection (Gas Town) ; hash-anchored edits (OmO).
- *Perte d'intention / décisions implicites* : Flappy Bird (Cognition 2025) ; Inter-Agent Misalignment = 36,94 % des échecs MAST (cf. Q1) ; « telephone game » des handoffs entre rôles (Anthropic 2026).
- *Désalignement entre rôles* :
  - le Verifier tente d'éditer le code de l'Executor (3,6× plus souvent sans barrière OS) et approuve 49 % des soumissions en échec — [TeamBench](https://arxiv.org/abs/2605.07073) (via extrait) ;
  - CooperBench classe les échecs en *expectation* 42 % (l'état du partenaire n'est pas intégré), *commitment* 32 % (promesses non tenues, affirmations invérifiables) et *communication* 26 % (questions sans réponse) — [CooperBench README](https://github.com/cooperbench/CooperBench).
- *Contention et aversion au risque* : locks gardés trop longtemps, puis agents qui évitent les tâches dures sous optimistic concurrency — [Cursor](https://cursor.com/blog/scaling-agents) (via extrait).
- *Amplification d'erreurs* : 17,2× sans coordinateur vs 4,4× avec — [Kim et al.](https://arxiv.org/abs/2512.08296) (via extrait).
- *Pollution de contexte* : des sorties de tests verbeuses saturent le contexte ; correctif : logs dans des fichiers — [Carlini](https://www.anthropic.com/engineering/building-c-compiler).
- *État de coordination périmé* : « Task status can lag » — [Agent teams docs](https://code.claude.com/docs/en/agent-teams).

### Inferences
- Placer l'humain aux frontières d'artefacts (spec, plan, merge) et s'appuyer sur des portes déterministes (tests, feature list JSON, hooks `TaskCompleted`) vaut mieux que le garder dans la boucle de chat. Magentic-UI suggère qu'un appel rare et ciblé (10 % des tâches) apporte beaucoup.
- Un verifier LLM ne remplace pas la QA : il faut des graders exécutables. L'humain arbitre les décisions implicites (style, UX, architecture) que la vérification automatique ne voit pas : c'est le rôle du PM ou du lead en agence.
- Les modes d'échec forment deux familles :
  - *coordination d'écriture* (conflits, duplication) : traitée par l'outillage ;
  - *alignement sémantique* (intention, attentes, vérification) : non résolu ; l'humain et les artefacts structurés y sont décisifs.

### Gaps
- Aucune étude quantitative trouvée sur la fréquence et le placement optimaux des checkpoints humains dans des MAS de génie logiciel. Détails de l'étude humaine de TeamBench (40 sessions) non consultés.
- Titres pertinents non lus : [Cheap Code, Costly Judgment: A Case Study on Governable Agentic Software Engineering, arXiv 2607.01087](https://arxiv.org/abs/2607.01087) ; [Coordination as an Architectural Layer for LLM-Based Multi-Agent Systems, arXiv 2605.03310](https://arxiv.org/abs/2605.03310) ; [Improving the Efficiency of Language Agent Teams with Adaptive Task Graphs, arXiv 2605.06320](https://arxiv.org/abs/2605.06320).

## Implications pour le POC / questions ouvertes
- **H1, découpage.** Hypothèse : « découpage par contexte + un seul écrivain par module + vérificateur à contexte propre » bat « pipeline de rôles PM→Archi→Dev→QA avec handoffs », en succès et en tokens.
  - Baseline : un agent seul + progress file.
  - Métriques : succès sur critères exécutables ; tokens (multiplicateur vs mono-agent) ; conflits de merge ; travail dupliqué ; taux de fausses approbations du vérificateur ; temps humain ; catégories d'échec CooperBench/MAST (expectation, commitment, communication, specification).
- **H2, état partagé.** Hypothèse : un « project state » externe, servi en projections par rôle, réduit les échecs d'attente par rapport à la messagerie libre, à coût de tokens égal ou moindre. Il contiendrait un task graph avec dépendances et claims, un journal de décisions/ADR et un progress JSON dérivé des tests. Aucune preuve n'existe : c'est une contribution possible du papier.
- **H3, checkpoints.** Hypothèse : trois checkpoints humains suffisent (co-planification de la spec, validation du plan, merge). Dans Claude Code : désactiver l'approbation automatique des plans, brancher des hooks `TaskCompleted` sur les tests, limiter à 3–5 agents.
- **Choix d'implémentation** :
  - worktrees + merge queue pour les agents dev ;
  - JSON pour l'état ;
  - résumés de handoff ≤ ~2 k tokens, avec références ;
  - lentilles de revue (sécurité, UX, perf) en lecture seule ;
  - budget de tokens par projet client : le multiplicateur 3–15× doit se justifier par la valeur.
- **Contradictions à garder visibles dans le papier** :
  - partage des traces complètes (Cognition 2025) vs résumés compacts (Anthropic, Claude Code), réconciliés par le single writer (Cognition 2026) ;
  - rôles-pipeline positifs (MetaGPT 2023-24) vs négatifs ou neutres (Anthropic 2026, TeamBench) ;
  - chiffres variables selon la version : CooperBench −30 % vs ~−50 % ; MAST 1 000+ vs 1 642 traces ;
  - statut de publication de Kim et al. ;
  - profondeur par défaut des subagents Codex.
- **Questions ouvertes** :
  - comment *mesurer* la conscience partagée : sonder un agent sur l'état des autres, compter les échecs d'attente ?
  - quelle granularité donner aux projections par rôle ?
  - comment faire persister un annuaire « qui sait quoi » d'une session à l'autre ?
  - comment protéger la confidentialité client quand des agents partagent une mémoire (contrôle d'accès à la Collaborative Memory, opacité A2A) ?
  - les résultats tiennent-ils avec des modèles 2026 plus forts ? Kim et al. et TeamBench suggèrent que la valeur de l'équipe baisse quand l'agent seul est déjà bon ;
  - quelle stabilité attendre de primitives encore expérimentales (agent teams) ?
