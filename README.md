# Sentinel

Comment travailler efficacement avec des agents IA sur des projets.

Démarche académique : **état de l'art → POC → papier**.

**Relecture en cours :** voir [RELECTURE.md](REVIEW-GUIDE.md).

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

Détail, hypothèses et forme envisagée : [problématique](0-framing/problem-statement.md).

## Structure

| Dossier | Contenu |
|---|---|
| [`0-cadrage/`](0-framing/) | Problématique, méthodologie, glossaire |
| [`1-etat-de-l-art/`](1-state-of-the-art/) | Synthèse transversale, synthèses par axe, outils, sources ; notes brutes datées dans `collecte/` |
| [`2-poc/`](2-poc/) | Modèle v0, gabarit, registre des hypothèses, protocole, scénario de référence, banc de capture |
| [`3-papier/`](3-paper/) | Rédaction |
| [`decisions/`](decisions/) | Décisions structurantes (ADR) |

[`AGENTS.md`](AGENTS.md) : règles pour les agents IA, source unique ; [`CLAUDE.md`](CLAUDE.md) l'importe.

## Avancement

| Phase | État |
|---|---|
| Cadrage | v1.1 — 2026-09-24 : hypothèses révisées après l'état de l'art, puis après la vérification des sources |
| État de l'art | Revue vérifiée — 2026-09-24 : 9 axes, 246 sources relues dans leur version primaire |
| POC | Conçu, non exécuté : modèle v0, gabarit testé sur Claude Code, Codex et OpenCode, scénario, protocole |
| Papier | Non démarré |
