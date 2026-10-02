# 0002 — Modèle v0 : trois couches sur fichiers standard

- Date : 2026-09-23
- Statut : proposée, à valider en relecture

## Contexte

L'état de l'art converge : isoler les contextes et partager des artefacts ; séparer le durable du périssable ; privilégier des fichiers standard, les outils changeant vite ([synthèse](../1-state-of-the-art/README.md)).

## Décision

1. Trois couches : connaissance projet (`projet/`), protocoles (skills), adaptateurs par outil ([modèle v0](../2-poc/model-v0.md)).
2. La connaissance est stockée en assertions YAML, avec une date de validité et une autorité ; la date d'enregistrement vient de git. Pas de base vectorielle ni de graphe en v0.
3. Les skills sont au format Agent Skills dans `.agents/skills/`, avec un lien `.claude/skills` pour Claude Code (vérifié en 2.1.281 ; seuls les liens par skill sont documentés).
4. Les contrôles sont confiés à un script déterministe (`projet.py`) plutôt qu'à des consignes.

## Conséquences

- Le modèle est lisible par un humain, versionné et portable.
- Les requêtes par date sont approximatives (statuts actuels) ; YAML dépend de PyYAML.
- Chaque composant a une hypothèse au [registre](../2-poc/hypothesis-register.md) et peut être retiré après ablation.
