# 0001 — Structure et conventions du repo

- Date : 2026-09-23
- Statut : acceptée

## Contexte

Repo de recherche créé vide. Contributeurs humains et agents, sur plusieurs plateformes. Domaine qui change chaque mois.

## Décision

1. Organisation par phase : `0-cadrage`, `1-etat-de-l-art`, `2-poc`, `3-papier` ; décisions dans `decisions/`.
2. Documentation en français. Règles IA (`AGENTS.md`) en anglais : format standard, plus compact en tokens.
3. `AGENTS.md` est la source unique des règles ; `CLAUDE.md` l'importe (`@AGENTS.md`).
4. Registre central des sources, avec niveau de preuve A–D ([méthodologie](../0-cadrage/methodologie.md)).
5. Notes de collecte datées, jamais réécrites (`collecte/<date>/`) ; synthèses vivantes, datées à chaque revue.

## Conséquences

- Le repo applique à lui-même les principes étudiés — source unique, traçabilité, datation — et sert de premier terrain d'observation.
- Une nouvelle plateforme ne demande qu'un fichier d'import, si elle ne lit pas `AGENTS.md` nativement.
