# État de l'art

Revue : 2026-09-23. Première collecte : huit recherches parallèles, une par axe, dont les notes brutes sont dans [`collecte/2026-09-23/`](collecte/2026-09-23/).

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

1. **Le facteur limitant est l'information fournie au modèle, plus que sa capacité.** Les modèles suivent leur contexte, même faux, plus de 60 % du temps. Ce contexte se dégrade avec sa longueur, même à 1 M tokens. Les échecs multi-agents dominants sont sémantiques : attentes erronées, décisions implicites. La question centrale est donc : quelle information atteint quel agent, à quel moment, avec quelle validité ([A1](a1-coordination.md), [A2](a2-contexte-evolutif.md)). Cette question ne dépend pas du modèle.
2. **Consensus : isoler les contextes, partager des artefacts.** Coordination, mémoire, sécurité et portabilité y arrivent chacune de leur côté. L'état durable vit dans des fichiers versionnés ; chaque agent n'en reçoit qu'une projection. Pour la sécurité, l'agent qui lit du contenu non fiable n'agit pas.
3. **On découpe le travail des agents par contexte, pas par rôle.** Un pipeline PM → dev → QA d'agents coûte plus en coordination qu'il ne rapporte. Les rôles restent des responsabilités humaines et des angles de vérification. Cela oblige à reformuler H1.
4. **Le durable et le périssable se séparent nettement.** Connaissance projet, outils, tests et état persistant gardent leur valeur. Consignes de comportement, orchestration imposée et personas vieillissent en 2 à 6 mois et peuvent devenir nuisibles. Le cas GPT-5.6 Sol + OmO (4 h contre moins d'1 h) en est un exemple typique ([A5](a5-adaptation-modeles.md), [A6](a6-perennite.md)).
5. **Il faut peu de consignes et beaucoup d'environnement.** Les guides des éditeurs demandent de retirer MUST, CRITICAL, plans et vérifications imposés. Un `AGENTS.md` généré fait perdre 3 % de réussite et coûte 20 % de plus. Un environnement riche en outils, tests et retours aide, en revanche.
6. **L'économie se mesure en coût par tâche réussie.** Le cache est le seul levier robuste. Beaucoup de leviers annoncés rapportent moins une fois mesurés, et le nombre d'étapes pèse plus que le prix au token ([A4](a4-economie.md)).
7. **Presque tout reste à mesurer.** L'essentiel des preuves vient des éditeurs ou de retours isolés. Les benchmarks publics sont saturés et en retard sur les modèles de septembre 2026. Un écart inférieur à 3 points relève du bruit. Il faut une suite d'évaluation interne, rejouée à chaque modèle ([A7](a7-evaluation.md)).
8. **Il faut miser sur les fichiers standard, pas sur un outil.** `AGENTS.md`, Agent Skills et MCP forment le socle commun. Les outils changent vite : un agent fermé, un autre retiré au grand public, un leader racheté ([A3](a3-agnosticite.md)).
9. **La sécurité passe par l'architecture.** L'injection de prompt n'est pas résolue. Les garanties viennent de la séparation des rôles d'agents, de l'isolation, des validations dans la forge et du choix des fournisseurs selon la sensibilité du client ([A9](a9-securite.md)).

## Lacunes, et contributions possibles

Pour chacun de ces points, aucune étude publique n'a été trouvée. Chacun peut devenir une contribution du POC et du papier.

- Un jeu de test de **contradictions sur documents de projet évolutifs**, en français.
- L'effet d'un **état partagé servi en vues par rôle** sur la coordination.
- Une comparaison contrôlée **harness lourd contre CLI nu** avec les modèles de 2026.
- La **valeur marginale d'un pack de spécialisation** par rapport au socle seul.
- L'**invalidation en cascade** de ce qui dépend d'une information remplacée.

## Limites de cette collecte

- **Poids des éditeurs.** Sur les 179 sources du [registre](sources.md), 24 sont évaluées par les pairs (A), 29 sont des préprints ou des benchmarks (B), 85 viennent d'éditeurs ou d'autres sources officielles (C) et 41 de la communauté ou de la presse (D).
- **Accès restreint.** Le proxy réseau bloquait de nombreux sites : arxiv.org, openai.com, metr.org, les docs Cursor, entre autres. Plusieurs chiffres viennent donc de résumés de moteur de recherche. Ils sont signalés dans les notes et doivent être vérifiés dans la source primaire avant le papier.
- **Recherche tronquée.** Le budget de recherches web de la session s'est épuisé avant la fin de la collecte : certains articles ne sont cités que par leur titre.
- **Récence.** Les modèles de septembre 2026 (Opus 5.5, GPT-6) sont sortis la veille de la collecte. Aucune mesure indépendante n'existe encore à leur sujet.
- **Une passe unique.** Chaque axe a été traité en une seule passe. Les notes de collecte restent brutes, telles que produites.
