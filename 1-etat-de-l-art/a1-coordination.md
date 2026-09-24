# A1 — Coordination multi-rôles

> **QR1** — Comment des rôles (agents et humains) parallèles ou dépendants restent-ils informés du travail des autres sans dégrader leur propre contexte ?
>
> Revue : 2026-09-24 · Collecte : [a1](collecte/2026-09-23/a1-coordination-multi-roles.md), [vérification](collecte/2026-09-24/verif-a1-coordination.md)

## Constats

1. **Le multi-agent paie en lecture parallélisable et coûte en écriture couplée.** Il consomme 3 à 10 fois plus de tokens qu'un agent seul selon Anthropic ; en conditions contrôlées, il obtient 2,8 à 5 fois moins de succès par token. Il gagne jusqu'à +81 % sur des tâches décomposables (analyse financière), mais perd 39 à 70 % en planification séquentielle et 1 à 13 % sur SWE-bench Verified (20 tâches). Deux agents pairs, chacun chargé d'une feature du même dépôt, réussissent en moyenne 30 % moins bien qu'un agent seul qui fait les deux, et près de moitié moins avec GPT-5 ou Claude Sonnet 4.5. [anthropic-2025-multiagent, anthropic-2026-multiagent, kim-2025-scaling, khatua-2026-cooperbench — A/B/C]
2. **Architecture qui tient en pratique :** hiérarchie peu profonde, contextes isolés, un seul écrivain par zone et une vérification séparée. On la retrouve chez Cognition en 2026 (« writes stay single-threaded ») et dans la délégation à un niveau de Claude Managed Agents. Cursor s'en approche sur ses chantiers longs : des planners créent les tâches, des workers les exécutent sans se coordonner, un judge décide à chaque cycle de continuer. [cursor-2026-scaling, cognition-2026-multiagents, claude-managed-agents — C]
3. **Découper par contexte, pas par rôle.** Dans une expérience d'Anthropic, des agents planner, implementer, tester et reviewer dépensent plus de tokens à se coordonner qu'à travailler. Sur TeamBench, une équipe planner, executor et verifier ne fait pas mieux qu'un agent seul en moyenne (+0,5 point, non significatif), que les rôles soient imposés par l'OS ou par le prompt ; son vérificateur LLM approuve 49 % des soumissions en échec. MetaGPT concluait l'inverse avec les modèles de 2023. [anthropic-2026-multiagent, teambench-2026, hong-2024-metagpt — A/B/C]
4. **Isoler les contextes, partager des artefacts.** Un sous-agent rend un résumé, souvent de 1 000 à 2 000 tokens, et des références (chemins, IDs). L'état durable vit hors contexte : graphe de tâches avec dépendances et réservations (claims), fichier de progression, liste de features en JSON, git. Communiquer davantage réduit les conflits de merge sans améliorer le succès. [anthropic-2025-context, anthropic-2025-harness, claudecode-agentteams, beads, khatua-2026-cooperbench — B/C/D]
5. **Les échecs dominants sont sémantiques.** Dans CooperBench, sur 50 échecs analysés à la main, 42 % viennent d'attentes erronées sur l'autre, 32 % d'engagements non tenus et 26 % de la communication. Dans MAST, près d'un tiers des échecs (32 %) relèvent du désalignement inter-agents. Worktrees et merge queues règlent les conflits de fichiers, pas les décisions implicites : une fusion sans conflit peut réunir des choix incompatibles. [khatua-2026-cooperbench, cemri-2025-mast, cognition-2025-dont — A/B/C]
6. **Un humain informé, sollicité au bon moment, rapporte beaucoup.** Sur GAIA, un utilisateur simulé qui connaît un plan de résolution fait passer la réussite de 30 % à 52 % : il amende le plan initial, n'est appelé à l'aide que dans 10 % des tâches et fournit la réponse finale dans 18 %. Les primitives natives n'imposent pas de revue humaine des plans : dans Claude Code, le plan d'un teammate est approuvé dès réception, sans relecture par le lead ; seules ses actions passent par les demandes de permission. [mozannar-2025-magenticui, claudecode-agentteams — B/C]
7. **Les plateformes convergent, sauf sur la profondeur.** Partout, des subagents à contexte isolé rendent un résumé plutôt qu'un historique, et le nombre d'agents actifs est plafonné (3 à 25 par défaut). La profondeur par défaut va de 1 niveau (OpenCode, Claude Managed Agents, Codex en multi-agent V1) à 3 (Claude Code) ; OpenAI n'impose plus de limite fixe (Codex en multi-agent V2, utilisé par GPT-6 ; API Responses ; état au 2026-09-24). Claude Code déclare sans autorité les rapports d'agents ; ses agent teams restent expérimentales. A2A v1.0 (2026-03-12) sert les échanges entre organisations, pas le partage de contexte dans un projet. [claudecode-subagents, claudecode-agentteams, claude-managed-agents, codex-subagents, openai-responses-multiagent, opencode-agents, a2a-protocol — C]

## Approches

| Approche | Principe | Preuves | Limites |
|---|---|---|---|
| Agent seul + état externe | Un contexte ; progression dans des fichiers | Référence de base [anthropic-2025-harness] | Saturation sur les longues tâches |
| Orchestrateur → workers | Délégation, retour de résumés | +90 % en recherche, chiffre éditeur [anthropic-2025-multiagent] | ~15× les tokens d'un chat ; peu adapté au code couplé |
| Un écrivain + agents conseil | Les autres agents relisent, conseillent, n'écrivent pas | Revue agent contre agent, chiffre éditeur [cognition-2026-multiagents] | Données éditeur |
| Planners / workers / judge | Workers indépendants, redémarrages périodiques | Grands chantiers autonomes, chiffres éditeur [cursor-2026-scaling] | Code peu maintenable selon une analyse tierce (1,3/5) [sig-2026-fastrender] |
| Pairs + état partagé | Coordination par fichier et verrous | 20 agents au débit de 2 ou 3 [cursor-2026-scaling] ; −30 % [khatua-2026-cooperbench] | Contention, aversion au risque |
| Pipeline de rôles (SOP) | PM → archi → dev → QA | Positif en 2023 [hong-2024-metagpt] ; neutre en moyenne en 2026, positif seulement quand l'agent seul échoue [teambench-2026] | Coût des handoffs ; l'executor ne reprend que 21 % des éléments critiques transmis par le planner [teambench-2026] |
| Blackboard / pub-sub | Tableau partagé, abonnements par rôle | Préprints hors génie logiciel [blackboard-2025] | Aucune évaluation en génie logiciel |
| Mémoire transactive | Annuaire « qui sait quoi » + dépôt partagé | Préprints 2026 [matm-2026, wu-2026-llmamem] | Embryonnaire |

## Tensions

- **Traces complètes ou résumés ?** Cognition (2025) partage les traces complètes, Anthropic ne transmet que des résumés. Cognition (2026) réconcilie les deux : plusieurs agents contribuent, un seul écrit [cognition-2025-dont, anthropic-2025-multiagent, cognition-2026-multiagents].
- **Valeur des rôles et force du modèle.** L'équipe aide quand l'agent seul peine et nuit quand il réussit déjà : au-delà d'environ 45 % de réussite de l'agent seul, ajouter des agents n'apporte rien ou nuit [kim-2025-scaling, teambench-2026]. Le bénéfice des rôles se réduit à mesure que les modèles progressent (voir [A6](a6-perennite.md)).

## Apports des sciences des organisations

Ces analogies sont étayées indirectement ; elles n'ont pas été testées sur des agents, sauf la mémoire transactive (préprints).

| Concept | Transposition |
|---|---|
| Mémoire transactive [wegner-1987] | Annuaire « qui sait quoi », externalisé dans des fichiers puisque les agents oublient entre sessions |
| Team Topologies [skelton-2019] | Charge cognitive ≈ budget de contexte. X-as-a-Service ≈ sous-agent sous contrat ; collaboration ≈ agent teams (coûteux) ; facilitating ≈ agent conseil |
| Loi de Brooks [brooks-1975] | Coûts de coordination mesurés (constat 1) ; l'« équipe chirurgicale » ≈ un écrivain assisté |
| Loi de Conway [conway-1968] | Un pipeline calqué sur l'organigramme PM → dev → QA reproduit ses silos |

## Pour le POC

- **Distinguer deux niveaux.** Les rôles du projet (tenus par des humains assistés d'agents) partagent un état. Les agents, eux, se découpent par contexte. H1 est révisée en ce sens dans la [problématique](../0-cadrage/problematique.md).
- **À tester :** un état de projet externe servi en vues par rôle, contre la messagerie libre. Seules existent des données exploratoires : dans CooperBench, deux agents qui partagent leur code (dépôt commun, ou scratchpad et liste de tâches autour d'un lead) réussissent 56 à 62 % des paires, contre 26 % par messagerie seule et 48 % pour un agent seul (50 paires, une graine, harnais corrigé depuis) [cooperbench-2026-team]. C'est une contribution possible.
- **Statuts dérivés de signaux vérifiables** (tests, merge) plutôt que déclarés. Les agents laissent des statuts périmés et approuvent trop facilement.
- **Mesures :** succès sur critères exécutables, multiplicateur de tokens par rapport à un agent seul, doublons, conflits, fausses approbations, temps humain, échecs classés selon CooperBench et MAST.
- **Questions ouvertes :** comment mesurer la conscience partagée (interroger un agent sur l'état des autres ?), quelle granularité donner aux vues par rôle, où placer les points de contrôle humains.
