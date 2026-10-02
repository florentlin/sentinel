# 0003 — Scénario fictif et pré-enregistrement

- Date : 2026-09-23
- Statut : acceptée

## Contexte

Le POC demande une vérité terrain connue. Les données client sont confidentielles ([A9](../1-state-of-the-art/a9-security.md)).

## Décision

1. Le premier terrain d'expérimentation est un scénario fictif (Fromagerie Valmerin). Aucune donnée client réelle n'entre dans le repo.
2. La vérité terrain est commitée avant toute exécution, et l'horodatage git fait foi (pré-enregistrement). Elle n'est jamais placée dans le contexte d'un agent évalué.
3. Un second scénario, écrit par une autre personne ou tiré d'un projet réel anonymisé, servira à limiter le biais d'auteur.

## Conséquences

- Les résultats restent reproductibles et publiables.
- La validité externe est limitée tant que le second scénario n'existe pas.
