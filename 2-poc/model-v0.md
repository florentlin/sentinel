# Modèle v0

Proposition à tester par le POC, déduite de l'[état de l'art](../1-state-of-the-art/README.md). Volontairement minimale. Les fichiers prêts à l'emploi sont dans le [gabarit](template/).

## Principes

| # | Principe | Appui |
|---|---|---|
| P1 | Isoler les contextes, partager des artefacts. | [A1](../1-state-of-the-art/a1-coordination.md) |
| P2 | Découper le travail des agents par contexte, pas par rôle ; un seul écrivain par zone. | A1 |
| P3 | Filtrer avant d'injecter : un agent ne voit que l'information valide et utile à sa tâche. | [A2](../1-state-of-the-art/a2-evolving-context.md) |
| P4 | Chaque information a une date de validité et une autorité. | A2 |
| P5 | Séparer le durable (connaissance, environnement) du périssable (consignes, adaptateurs). | [A6](../1-state-of-the-art/a6-durability.md) |
| P6 | Des instructions minimales, écrites ou relues par des humains et évaluées avant adoption. | A2, [A5](../1-state-of-the-art/a5-model-adaptation.md) |
| P7 | Contrôler par des vérifications déterministes plutôt que par des consignes. | A1, A6 |
| P8 | L'humain valide aux frontières : spec, plan, fusion, arbitrage. | A1, [A9](../1-state-of-the-art/a9-security.md) |
| P9 | L'agent qui lit du contenu non fiable n'agit pas ; celui qui agit ne le lit pas. | A9 |
| P10 | La portabilité passe par des fichiers standard et des scripts. | [A3](../1-state-of-the-art/a3-agnosticism.md) |

## Couche 1 — Connaissance projet

Un dossier `projet/` versionné, dans le dépôt principal ou dans un dépôt dédié partagé entre les rôles.

| Fichier | Contenu | Qui écrit |
|---|---|---|
| `README.md` | Objet, parties prenantes, hiérarchie des sources | PM |
| `roles.md` | Annuaire : titulaire, périmètre d'écriture, vue lue, qui consulter pour quoi | PM |
| `etat.md` | État par rôle : en cours, bloqué, fait (avec preuve) | Chaque rôle, dans sa section |
| `journal.md` | Événements datés, une ligne chacun, en ajout seul | Tous |
| `assertions.yaml` | Faits, exigences, contraintes | Protocole « intégrer » |
| `questions.yaml` | Conflits et questions ouvertes | Protocole « intégrer », tous |
| `decisions/` | Arbitrages et ADR | PM |
| `glossaire.md` | Langage du projet | Tous |
| `sources/` | Entrées converties en Markdown, datées, jamais modifiées | Protocole « intégrer » |

`roles.md` sert d'annuaire « qui sait quoi » (mémoire transactive). `journal.md` permet à chaque rôle de lire ce qui a changé depuis sa dernière session.

### Assertion

```yaml
- id: A-031
  enonce: Le paiement accepte la carte bancaire (Stripe) et PayPal.
  sujet: paiement
  statut: validee          # proposee | validee | contestee | remplacee | abandonnee
  valide_depuis: 2026-10-02
  source: sources/2026-10-02-cr-copil-2.md#arbitrages
  auteur: C. Roux (cliente, directrice e-commerce)
  autorite: 2              # rang dans la hiérarchie du projet
  remplace: [A-012]
  roles: [dev, qa]
```

- Une assertion n'est jamais supprimée : elle passe à `remplacee` ou `abandonnee`.
- `valide_depuis` date le fait dans le monde. L'historique git donne la date à laquelle le projet l'a enregistré.
- `roles` sert à construire les vues par rôle.
- Un livrable qui dépend d'une assertion cite son identifiant (« Couvre : A-031 »). Quand l'assertion est remplacée, le script liste ces livrables comme « à revoir ». C'est une invalidation en cascade minimale.

### Hiérarchie des sources

Déclarée dans `projet/README.md`. Celle-ci est la valeur par défaut ; chaque client l'ajuste selon sa façon de valider.

1. Contrat, avenant signé
2. Arbitrage validé par le client
3. Spécification validée par le client
4. Compte rendu validé par le client
5. Email d'un décideur client
6. Compte rendu non validé, email d'un non-décideur
7. Oral, chat, transcription brute

**Règle de remplacement :** une assertion en remplace une autre seulement si elle est plus récente **et** d'autorité égale ou supérieure (rang inférieur ou égal).

| Cas | Traitement |
|---|---|
| Plus récente, autorité inférieure | Question ouverte |
| Plus ancienne (import tardif) | Ignorée, avec une trace au journal |
| Erreur probable (transcription, chiffre aberrant) | Signalée, sans créer d'assertion |

## Couche 2 — Protocoles

Procédures courtes, sous forme de skills au format standard, chargées à la demande ([`gabarit/.agents/skills/`](template/.agents/skills/)).

| Skill | Déclencheur | Étapes |
|---|---|---|
| `integrer-source` | Nouvelle source (réunion, email, document) | 1. Convertir en Markdown dans `sources/`, avec date, type, auteur et validation. 2. Extraire les assertions candidates, en lecture seule. 3. Classer chaque candidate face aux assertions actives du même sujet : nouvelle, doublon, confirmation, remplacement, conflit, erreur probable. 4. Appliquer la règle de remplacement ; ouvrir une question en cas de conflit. 5. Lister les livrables à revoir. 6. Écrire une ligne au journal. |
| `arbitrer` | Question ouverte | L'humain tranche. La décision devient une assertion d'autorité 2 (et un ADR si elle est structurante). La question est fermée et le journal mis à jour. |
| `prendre-poste` | Début de session d'un rôle | Lire sa fiche dans `roles.md`, `etat.md`, le journal depuis la dernière session et la vue de son rôle. Le reste se lit à la demande. |
| `passer-la-main` | Fin d'une tâche | Mettre à jour sa section d'`etat.md`, avec la preuve. Écrire une ligne au journal : ce qui est fait, les décisions, l'impact sur les autres rôles, les points ouverts. |
| `verifier` | Avant une validation humaine | Un relecteur à contexte propre, en lecture seule, compare le livrable aux assertions actives et renvoie ses écarts au rôle propriétaire. |

Deux protocoles ne sont pas des skills : la **mise en place** d'un projet (choisir le pack de typologie, importer l'historique en le datant à l'événement, écrire un `AGENTS.md` réduit aux conventions non standard) et la **revue du harness** (à chaque nouveau modèle, rejouer le protocole d'ablation et tenir le [registre des hypothèses](hypothesis-register.md)).

Les vérifications déterministes sont assurées par [`projet.py`](template/tools/project.py) plutôt que par des consignes : schéma des assertions, règle de remplacement, références valides, livrables à revoir.

## Couche 3 — Adaptateurs

Minces et jetables : chacun se justifie par une mesure.

| Élément | Socle | Claude Code | Codex | OpenCode | API directe |
|---|---|---|---|---|---|
| Règles | `AGENTS.md` | `CLAUDE.md` = `@AGENTS.md` dans chaque dossier doté d'un `AGENTS.md` | Natif, de la racine au dossier de lancement | Natif | Injecté dans le prompt système |
| Protocoles | `.agents/skills/` | Lien `.claude/skills` → `../.agents/skills`, qui fonctionne sans être documenté ([capture](capture/README.md)) | Natif | Natif (lit aussi `.claude/skills/`) | Chargement par le client applicatif |
| Vues, vérifications | `outils/projet.py` | Shell | Shell | Shell | Appel direct |
| Modèle et effort | Table ci-dessous | Réglages, sous-agents | `.codex/config.toml` (projet de confiance), `.codex/agents/*.toml` | Configuration par agent | Paramètres d'API |
| Sécurité | Conteneur, proxy de sortie, politique centrale | Réglages gérés ; sandbox à activer (désactivé par défaut) | `requirements.toml`, sandbox | Permissions ; conteneur obligatoire (pas de sandbox) | Passerelle |

### Routage de départ

Valeurs à mesurer, pas des recommandations.

| Tâche | Modèle | Effort | Raison |
|---|---|---|---|
| Classer une assertion candidate | Modèle de décision (Jev ou alternative locale) ou petit modèle, puis escalade au-dessus d'un seuil d'incertitude | — | Décision typée, volume élevé |
| Extraire les assertions d'une source | Modèle intermédiaire | Bas à moyen | Lecture, peu de raisonnement |
| Tâches de rôle : plan, tests, état | Modèle courant | Défaut, escalade sur échec vérifiable | — |
| Relecture | Autre famille de modèles si possible | Moyen | Diversité des erreurs |
| Arbitrage | Humain | — | Responsabilité |

## Hors périmètre v0

Pas d'orchestrateur maison, de base vectorielle ni de graphe de connaissances. Ce sont des options à évaluer après les mesures sur la version minimale.
