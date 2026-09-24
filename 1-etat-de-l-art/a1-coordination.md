# A1 — Coordination multi-rôles

> **QR1** — Comment des rôles (agents et humains) parallèles ou dépendants restent-ils informés du travail des autres sans dégrader leur propre contexte ?
>
> Revue : 2026-09-24 · Collecte : [a1](collecte/2026-09-23/a1-coordination-multi-roles.md), [vérification](collecte/2026-09-24/verif-a1-coordination.md)

## Constats

1. **Le multi-agent paie en lecture parallélisable et coûte en écriture couplée.** Il consomme 3 à 10 fois plus de tokens qu'un agent seul selon Anthropic. Il gagne jusqu'à +81 % sur des tâches décomposables (analyse financière), mais perd 39 à 70 % en planification séquentielle. Deux agents pairs codant chacun une feature d'un même dépôt réussissent en moyenne 30 % moins bien qu'un agent seul chargé des deux. [anthropic-2025-multiagent, anthropic-2026-multiagent, kim-2025-scaling, khatua-2026-cooperbench — A/B/C]
2. **Architecture qui tient en pratique :** hiérarchie peu profonde, contextes isolés, un seul écrivain par zone, vérification séparée. Cognition l'applique en 2026 (« writes stay single-threaded »), comme Claude Managed Agents et sa délégation à un niveau. Cursor s'en approche. [cursor-2026-scaling, cognition-2026-multiagents, claude-managed-agents — C]
3. **Découper par contexte, pas par rôle.** Dans une expérience d'Anthropic, des agents planner, implementer, tester et reviewer dépensent plus de tokens à se coordonner qu'à travailler. Sur TeamBench, une équipe planner, executor, verifier ne bat pas un agent seul en moyenne (+0,5 point, non significatif), même avec des rôles imposés par l'OS ; son vérificateur approuve 49 % des soumissions en échec. MetaGPT concluait l'inverse avec les modèles de 2023. [anthropic-2026-multiagent, teambench-2026, hong-2024-metagpt — A/B/C]
4. **Isoler les contextes, partager des artefacts.** Un sous-agent rend un résumé (souvent 1 000 à 2 000 tokens) et des références. L'état durable vit hors contexte : graphe de tâches avec dépendances et réservations, fichier de progression, liste de features en JSON, git. Communiquer davantage réduit les conflits de merge sans améliorer le succès. [anthropic-2025-context, anthropic-2025-harness, claudecode-agentteams, beads, khatua-2026-cooperbench — B/C/D]
5. **Les échecs dominants sont sémantiques.** Dans CooperBench, 42 % des échecs viennent d'attentes erronées sur l'autre, 32 % d'engagements non tenus et 26 % de la communication. Dans MAST, 32 % relèvent du désalignement inter-agents. Worktrees et merge queues règlent les conflits de fichiers, pas les décisions implicites. [khatua-2026-cooperbench, cemri-2025-mast, cognition-2025-dont — A/B/C]
6. **Un humain informé, sollicité au bon moment, rapporte beaucoup.** Sur GAIA, un utilisateur simulé muni d'un plan de résolution porte la réussite de 30 % à 52 % : il n'est appelé à l'aide que dans 10 % des tâches et fournit la réponse finale dans 18 %. Aucune primitive native n'impose de revue humaine des plans : Claude Code approuve d'office le plan d'un teammate ; seules ses actions passent par les demandes de permission. [mozannar-2025-magenticui, claudecode-agentteams — B/C]
7. **Les plateformes convergent, sauf sur la profondeur.** Partout, des subagents à contexte isolé, en nombre plafonné, rendent un résumé, pas leur historique. Profondeur par défaut : de 1 niveau (OpenCode, Claude Managed Agents) à 3 (Claude Code), sans limite fixe chez OpenAI (Codex multi-agent V2, API Responses ; état au 2026-09-24). Claude Code déclare sans autorité les rapports d'agents ; ses agent teams restent expérimentales. A2A v1.0 (2026-03-12) vise les échanges entre organisations, pas le contexte partagé d'un projet. [claudecode-subagents, claudecode-agentteams, claude-managed-agents, codex-subagents, openai-responses-multiagent, opencode-agents, a2a-protocol — C]

## Approches

| Approche | Principe | Preuves | Limites |
|---|---|---|---|
| Agent seul + état externe | Un contexte, progression en fichiers | Référence de base [anthropic-2025-harness] | Saturation sur les longues tâches |
| Orchestrateur → workers | Délégation, retour de résumés | +90 % en recherche, chiffre éditeur [anthropic-2025-multiagent] | ~15× les tokens d'un chat ; peu adapté au code couplé |
| Un écrivain + agents conseil | Les autres agents relisent, conseillent, n'écrivent pas | Revue agent contre agent [cognition-2026-multiagents] | Données éditeur |
| Planners / workers / judge | Workers indépendants, redémarrages périodiques | Grands chantiers autonomes, chiffres éditeur [cursor-2026-scaling] | Code peu maintenable selon une analyse tierce (1,3/5) [sig-2026-fastrender] |
| Pairs + état partagé | Coordination par fichier et verrous | 20 agents au débit de 2 ou 3 [cursor-2026-scaling] ; −30 % [khatua-2026-cooperbench] | Contention, aversion au risque |
| Pipeline de rôles (SOP) | PM → archi → dev → QA | Positif en 2023 [hong-2024-metagpt] ; neutre en moyenne en 2026 [teambench-2026] | Coût des handoffs, perte d'information [teambench-2026] |
| Blackboard / pub-sub | Tableau partagé, abonnements par rôle | Préprints [blackboard-2025] | Aucune évaluation en génie logiciel |
| Mémoire transactive | Annuaire « qui sait quoi » + dépôt partagé | Préprints 2026 [matm-2026, wu-2026-llmamem] | Embryonnaire |

## Tensions

- **Traces complètes ou résumés ?** Cognition (2025) partage les traces complètes, Anthropic ne transmet que des résumés. Cognition (2026) les réconcilie (constat 2) [cognition-2025-dont, anthropic-2025-multiagent, cognition-2026-multiagents].
- **Valeur des rôles et force du modèle.** L'équipe aide quand l'agent seul peine ; quand il dépasse environ 45 % de réussite, elle n'apporte rien ou nuit [kim-2025-scaling, teambench-2026]. Le bénéfice des rôles décroît à mesure que les modèles progressent ([A6](a6-perennite.md)).

## Apports des sciences des organisations

Analogies étayées indirectement, non testées sur des agents, sauf la mémoire transactive (préprints).

| Concept | Transposition |
|---|---|
| Mémoire transactive [wegner-1987] | Annuaire « qui sait quoi » externalisé en fichiers, les agents oubliant entre sessions |
| Team Topologies [skelton-2019] | Charge cognitive ≈ budget de contexte. X-as-a-Service ≈ sous-agent sous contrat ; collaboration ≈ agent teams (coûteux) ; facilitating ≈ agent conseil |
| Loi de Brooks [brooks-1975] | Coûts de coordination mesurés (constat 1) ; l'« équipe chirurgicale » ≈ un écrivain assisté |
| Loi de Conway [conway-1968] | Un pipeline calqué sur l'organigramme PM → dev → QA reproduit ses silos |

## Pour le POC

- **Distinguer deux niveaux.** Les rôles du projet (humains assistés d'agents) partagent un état ; les agents se découpent par contexte. H1 est révisée en ce sens ([problématique](../0-cadrage/problematique.md)).
- **À tester :** un état de projet externe servi en vues par rôle, contre la messagerie libre. Contribution possible : seules existent des données exploratoires (CooperBench, harnais corrigé depuis), où un état partagé (56 à 62 % de succès) bat la messagerie seule (26 %) et l'agent seul (48 %) [cooperbench-2026-team].
- **Statuts dérivés de signaux vérifiables** (tests, merge) plutôt que déclarés. Les agents laissent des statuts périmés et approuvent trop facilement.
- **Mesures :** succès sur critères exécutables, multiplicateur de tokens face à un agent seul, doublons, conflits, fausses approbations, temps humain, échecs classés selon CooperBench et MAST.
- **Questions ouvertes :** comment mesurer la conscience partagée ([A7](a7-evaluation.md)), quelle granularité donner aux vues par rôle, où placer les points de contrôle humains.
