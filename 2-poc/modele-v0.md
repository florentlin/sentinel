# Modèle v0

Proposition à tester par le POC, déduite de l'état de l'art ([synthèse](../1-etat-de-l-art/README.md)). Version 0 : volontairement minimale.

## Principes

| # | Principe | Appui |
|---|---|---|
| P1 | Isoler les contextes, partager des artefacts. | [A1](../1-etat-de-l-art/a1-coordination.md) |
| P2 | Découper le travail des agents par contexte, pas par rôle ; un seul écrivain par zone. | A1 |
| P3 | Filtrer avant d'injecter : un agent ne voit que l'information valide et utile à sa tâche. | [A2](../1-etat-de-l-art/a2-contexte-evolutif.md) |
| P4 | Chaque information a une date de validité et une autorité. | A2 |
| P5 | Séparer le durable (connaissance, protocoles) du périssable (adaptateurs). | A2, [A6](../1-etat-de-l-art/a6-perennite.md) |
| P6 | Des instructions minimales, écrites par des humains. | A2 |
| P7 | Des statuts dérivés de signaux vérifiables (tests, fusion). | A1 |
| P8 | L'humain valide aux frontières : spec, plan, fusion, arbitrage. | A1, [A9](../1-etat-de-l-art/a9-securite.md) |
| P9 | L'agent qui lit du contenu non fiable n'agit pas ; celui qui agit ne le lit pas. | A9 |
| P10 | La portabilité passe par des fichiers standard et des scripts, pas par les fonctions d'une plateforme. | [A3](../1-etat-de-l-art/a3-agnosticite.md) |

## Couche 1 — Connaissance projet

Un dossier `projet/` versionné, dans le dépôt principal ou dans un dépôt dédié partagé entre les rôles.

| Fichier | Contenu | Qui écrit |
|---|---|---|
| `README.md` | Objet, parties prenantes, hiérarchie des sources | PM |
| `roles.md` | Annuaire : titulaire, périmètre d'écriture, vue lue, qui consulter pour quoi | PM |
| `etat.md` | État par rôle : en cours, bloqué, fait (avec preuve) | Chaque rôle, dans sa section |
| `journal.md` | Événements datés, une ligne chacun, en ajout seul | Tous |
| `assertions.yaml` | Faits, exigences, contraintes | Protocole d'intégration |
| `questions.md` | Conflits et questions ouvertes | Protocole d'intégration, tous |
| `decisions/` | ADR | PM, architecte |
| `glossaire.md` | Langage du projet | Tous |
| `sources/` | Entrées converties en Markdown, datées, jamais modifiées | Protocole d'intégration |

`roles.md` joue le rôle d'annuaire « qui sait quoi » (mémoire transactive) ; `journal.md` permet à chaque rôle de lire ce qui a changé depuis sa dernière session.

### Assertion

```yaml
- id: A-031
  enonce: Le paiement accepte Stripe et PayPal.
  sujet: paiement
  statut: validee          # proposee | validee | contestee | remplacee | abandonnee
  valide_depuis: 2026-10-02
  source: sources/2026-10-02-cr-copil-2.md#decisions
  auteur: C. Roux (client, directrice e-commerce)
  autorite: 4              # rang dans la hiérarchie du projet
  remplace: [A-012]
  roles: [dev, qa]
```

- Une assertion n'est jamais supprimée : elle passe à `remplacee` ou `abandonnee`.
- La date d'enregistrement est donnée par l'historique git ; `valide_depuis` donne la date dans le monde.
- `roles` sert à construire les vues par rôle.

### Hiérarchie des sources

Déclarée dans `projet/README.md` ; celle-ci est la valeur par défaut, que chaque client ajuste selon sa façon de valider.

1. Contrat, avenant signé
2. Arbitrage validé par le client
3. Spécification validée par le client
4. Compte rendu validé par le client
5. Email d'un décideur client
6. Compte rendu non validé, email d'un non-décideur
7. Oral, chat, notes internes

**Règle de remplacement :** une assertion en remplace une autre seulement si elle est plus récente **et** d'autorité égale ou supérieure. Sinon, une question est ouverte.

## Couche 2 — Protocoles

Procédures courtes, destinées à devenir des skills (chargées à la demande).

| Protocole | Déclencheur | Étapes |
|---|---|---|
| **Intégrer** | Nouvelle source (réunion, email, document) | 1. Convertir en Markdown dans `sources/`, avec date, type, auteur et autorité. 2. Un agent **lecteur**, sans secrets ni droits d'écriture sur le code, extrait les assertions candidates. 3. Classer chaque candidate face aux assertions actives du même sujet : nouvelle, doublon, confirmation, remplacement, conflit. 4. Appliquer la règle de remplacement ; ouvrir une question en cas de conflit. 5. Marquer « à revoir » ce qui dépend d'une assertion remplacée (tâches, tests, décisions). 6. Une ligne au journal. |
| **Arbitrer** | Question ouverte | L'humain responsable tranche. La décision devient une assertion d'autorité 2, et un ADR si elle est structurante. La question est fermée et le journal mis à jour. |
| **Prendre son poste** | Début de session d'un rôle | Lire sa fiche dans `roles.md`, `etat.md`, le journal depuis la dernière session et la vue des assertions de son rôle. Le reste se lit à la demande. |
| **Passer la main** | Fin d'une tâche | Mettre à jour sa section d'`etat.md`, avec la preuve (tests, PR). Écrire une ligne au journal : ce qui est fait, les décisions prises, l'impact sur les autres rôles, les points ouverts. |
| **Vérifier** | Avant une validation humaine | Des relecteurs à contexte propre, en lecture seule, un par angle (conformité aux assertions, QA, sécurité, UX), renvoient leurs remarques au rôle propriétaire. |
| **Mettre en place** | Nouveau projet | Choisir la typologie, qui fournit un gabarit de connaissances : glossaire, checklists, hiérarchie des sources, rôles. Importer l'historique en le datant à l'événement, pas à l'import. Écrire un `AGENTS.md` réduit aux conventions non standard. |
| **Revoir le harness** | Nouveau modèle ou nouvelle version d'outil | Rejouer le protocole d'ablation sur le scénario de référence, puis retirer les adaptateurs qui n'apportent plus rien. |

La classification de l'étape 3 d'**Intégrer** est une décision typée : c'est la première candidate pour un modèle de décision léger (voir [A5](../1-etat-de-l-art/a5-adaptation-modeles.md)).

## Couche 3 — Adaptateurs

Minces et jetables : chacun se justifie par une mesure (protocole « Revoir le harness »).

| Élément | Forme portable | Adaptation par plateforme |
|---|---|---|
| Règles | `AGENTS.md` minimal | Voir [A3](../1-etat-de-l-art/a3-agnosticite.md) |
| Protocoles | Skills au format standard (`SKILL.md`) | Emplacement propre à chaque outil |
| Vues par rôle | Script lancé en ligne de commande | Aucune |
| Routage modèle et effort | Table tâche → modèle et effort | Configuration par agent de chaque outil |
| Sécurité | Politique centrale versionnée, conteneur, proxy de sortie | Réglages natifs en seconde couche |

## Hors périmètre v0

Pas d'orchestrateur maison, de base vectorielle ni de graphe de connaissances : ce sont des options à évaluer après les mesures sur la version minimale.
