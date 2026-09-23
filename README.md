# Sentinel

Comment travailler efficacement avec des agents IA sur des projets.

Démarche académique : **état de l'art → POC → papier**.

## Questions de recherche

1. **Coordination** — des rôles parallèles ou dépendants, informés des autres sans saturer leur contexte.
2. **Contexte évolutif** — informations continues, hétérogènes, parfois contradictoires.
3. **Agnosticité** — Claude Code, Codex, OpenCode, API directe.
4. **Économie** — tokens, coût, temps.
5. **Adaptation aux modèles** — dosage du harness et de l'effort de raisonnement.
6. **Pérennité** — un nouveau modèle chaque mois.
7. **Évaluation** — mesurer « efficacement ».
8. **Socle et spécialisation** — un modèle commun, une mise en place par typologie de projet.
9. **Sécurité et confidentialité** — données et projets clients.

Détail, hypothèses et forme envisagée : [problématique](0-cadrage/problematique.md).

## Structure

| Dossier | Contenu |
|---|---|
| [`0-cadrage/`](0-cadrage/) | Problématique, méthodologie, glossaire |
| [`1-etat-de-l-art/`](1-etat-de-l-art/) | Synthèses par axe, outils, sources ; notes brutes datées dans `collecte/` |
| [`2-poc/`](2-poc/) | Expérimentations |
| [`3-papier/`](3-papier/) | Rédaction |
| [`decisions/`](decisions/) | Décisions structurantes (ADR) |

[`AGENTS.md`](AGENTS.md) : règles pour les agents IA, source unique ; [`CLAUDE.md`](CLAUDE.md) l'importe.

## Avancement

| Phase | État |
|---|---|
| Cadrage | v0 — 2026-09-23 |
| État de l'art | Collecte initiale — 2026-09-23 |
| POC | Non démarré |
| Papier | Non démarré |
