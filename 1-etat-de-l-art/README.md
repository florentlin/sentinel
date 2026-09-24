# État de l'art

Revue : 2026-09-24. Collecte le 2026-09-23 (huit recherches parallèles, une par axe ; notes dans [`collecte/2026-09-23/`](collecte/2026-09-23/)), puis vérification le 2026-09-24 dans les sources primaires (notes dans [`collecte/2026-09-24/`](collecte/2026-09-24/)).

## Index

| Axe | Synthèse | Question |
|---|---|---|
| A1 | [Coordination multi-rôles](a1-coordination.md) | Partager l'avancement sans saturer les contextes |
| A2 | [Contexte évolutif](a2-contexte-evolutif.md) | Informations continues, hétérogènes, contradictoires |
| A3 | [Agnosticité](a3-agnosticite.md) | Claude Code, Codex, OpenCode, API |
| A4 | [Économie](a4-economie.md) | Tokens, coût, temps |
| A5 | [Adaptation aux modèles](a5-adaptation-modeles.md) | Effort, routage, Jev |
| A6 | [Pérennité](a6-perennite.md) | Harness face aux nouveaux modèles |
| A7 | [Évaluation](a7-evaluation.md) | Mesurer l'efficacité |
| A8 | [Socle et spécialisation](a8-socle-specialisation.md) | Modèle commun, typologies de projet |
| A9 | [Sécurité et confidentialité](a9-securite.md) | Données et projets clients |
| — | [Outils](outils.md) · [Sources](sources.md) | Catalogue ; registre des sources |

## Synthèse transversale

1. **Le facteur limitant est l'information fournie au modèle, plus que sa capacité.** Les modèles suivent leur contexte, même faux, plus de 60 % du temps. Ce contexte se dégrade avec sa longueur ; les éditeurs annoncent des progrès à 1 M tokens, mais retrouver un fait n'est pas résoudre une contradiction. Les échecs multi-agents dominants sont sémantiques : attentes erronées, décisions implicites. La question centrale est donc : quelle information atteint quel agent, à quel moment, avec quelle validité ([A1](a1-coordination.md), [A2](a2-contexte-evolutif.md)). Cette question ne dépend pas du modèle.
2. **Consensus : isoler les contextes, partager des artefacts.** Coordination, mémoire, sécurité et portabilité y arrivent chacune de leur côté. L'état durable vit dans des fichiers versionnés ; chaque agent n'en reçoit qu'une projection. Pour la sécurité, l'agent qui lit du contenu non fiable n'agit pas.
3. **On découpe le travail des agents par contexte, pas par rôle.** Un pipeline PM → dev → QA d'agents n'apporte rien en moyenne et coûte en coordination. Au-delà d'environ 45 % de réussite d'un agent seul, ajouter des agents n'apporte rien ou nuit. Les rôles restent des responsabilités humaines et des angles de vérification. Cela oblige à reformuler H1.
4. **Le durable et le périssable se séparent nettement.** Connaissance projet, outils, tests et état persistant gardent leur valeur. Consignes de comportement, orchestration imposée et personas vieillissent vite, d'autant plus que la tâche est facile pour le modèle, et peuvent devenir nuisibles. Le cas GPT-5.6 Sol + OmO (4 h contre moins d'1 h) en est un exemple typique ; la dérive d'OmO avec GPT-5.6 est documentée dans son propre dépôt ([A5](a5-adaptation-modeles.md), [A6](a6-perennite.md)).
5. **Il faut peu de consignes et beaucoup d'environnement.** Les guides des éditeurs demandent de retirer MUST, CRITICAL, plans et vérifications imposés. Les fichiers d'instructions, générés ou écrits à la main, n'améliorent pas significativement la réussite et coûtent environ 20 % de plus : il faut les garder minimaux et les mesurer. Un environnement riche en outils, tests et retours aide, en revanche.
6. **L'économie se mesure en coût par tâche réussie.** Le cache est le seul levier robuste. Beaucoup de leviers annoncés rapportent moins une fois mesurés, et le nombre d'étapes pèse plus que le prix au token ([A4](a4-economie.md)).
7. **Presque tout reste à mesurer.** L'essentiel des preuves vient des éditeurs ou de retours isolés. Les benchmarks publics sont saturés ou en retard : au 2026-09-24, seul l'indice composite d'Artificial Analysis compare les modèles sortis le 2026-09-22 ; Terminal-Bench, devenu continu, couvre ceux du début du mois. La triche des agents (reward hacking) fausse désormais des classements. Un écart inférieur à 3 points relève du bruit. Il faut une suite d'évaluation interne, rejouée à chaque modèle ([A7](a7-evaluation.md)).
8. **Il faut miser sur les fichiers standard, pas sur un outil.** `AGENTS.md`, Agent Skills et MCP forment le socle commun : le gabarit du POC est chargé par Claude Code, Codex et OpenCode, moyennant un lien pour Claude Code ([capture](../2-poc/capture/README.md)). Les outils changent vite : un agent fermé, un autre retiré au grand public, un leader racheté ([A3](a3-agnosticite.md)).
9. **La sécurité passe par l'architecture.** L'injection de prompt n'est pas résolue. Les garanties viennent de la séparation des rôles d'agents, de l'isolation, des validations dans la forge et du choix des fournisseurs selon la sensibilité du client. Elles restent bornées à leur modèle de menace : le cas d'un contenu non fiable qui doit déclencher l'action n'est pas résolu ([A9](a9-securite.md)).

## Lacunes, et contributions possibles

Pour chacun de ces points, aucune étude publique n'a été trouvée, ni lors de la collecte ni lors de la vérification. Chacun peut devenir une contribution du POC et du papier.

- Un jeu de test de **contradictions sur documents de projet évolutifs**, en français. GDPval (2025-10) évalue des livrables ponctuels hors code, pas le travail de projet dans la durée.
- L'effet d'un **état partagé servi en vues par rôle** sur la coordination ; seules existent des données exploratoires (CooperBench).
- Une comparaison contrôlée **harness lourd contre CLI nu** avec les modèles de 2026.
- La **valeur marginale d'un pack de spécialisation** par rapport au socle seul.
- L'**invalidation en cascade** de ce qui dépend d'une information remplacée.

## Limites

- **Poids des éditeurs.** Sur les 246 sources du [registre](sources.md), 30 sont évaluées par les pairs (A), 38 sont des préprints, benchmarks ou données (B), 130 viennent d'éditeurs ou d'autres sources officielles (C) et 48 de la communauté ou de la presse (D). La vérification a surtout ajouté des documentations d'éditeurs, pour dater des faits techniques.
- **Vérification du 2026-09-24.** Réseau ouvert, 501 affirmations relues dans leur source primaire : 328 confirmées, 59 corrigées, 95 nuancées, 2 infirmées, 17 non vérifiables. Les corrections sont intégrées aux synthèses ; le détail est dans les notes de vérification.
- **Accès.** Les issues et discussions GitHub sont restées hors de portée de l'environnement : les constats qui ne reposent que sur elles sont signalés. openai.com, protégé contre les robots, a été lu via un service de lecture.
- **Récence.** Les modèles de septembre 2026 (Opus 5.5, GPT-6 Sol et Luna) sont sortis le 2026-09-22. Seul l'indice composite d'Artificial Analysis les compare ; SWE-bench, METR et HAL n'en disent rien ([A5](a5-adaptation-modeles.md)).
- **Agents.** Collecte et vérification ont été faites par des agents, un par axe. Les notes restent brutes, telles que produites ; un contrôle humain par échantillon reste à faire avant le papier.
