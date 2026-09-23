# Relecture — base du 2026-09-23

À supprimer une fois la relecture faite ; les décisions prises iront dans `decisions/`.

## Parcours de lecture (environ 30 min)

1. [Synthèse transversale de l'état de l'art](1-etat-de-l-art/README.md)
2. [Problématique v1](0-cadrage/problematique.md) : hypothèses révisées
3. [Modèle v0](2-poc/modele-v0.md), puis le [gabarit](2-poc/gabarit/) pour voir le concret
4. [Scénario](2-poc/scenario/README.md) et sa [vérité terrain](2-poc/scenario/verite-terrain/README.md)
5. [Protocole](2-poc/protocole.md)

Pour approfondir : les synthèses A1 à A9 ; les notes de `collecte/` sont brutes.

## Ce que l'état de l'art change à l'intention de départ

- **Rôles.** Faire tenir un rôle par agent (PM, dev, QA) coûte plus qu'il ne rapporte. On découpe les agents par contexte ; les rôles restent humains et partagent un état de projet (H1).
- **Harness.** Il faut distinguer les béquilles, périssables, de l'environnement, durable. Le cas GPT-5.6 Sol + OmO correspond à un mécanisme documenté : des consignes impératives et contradictoires font brûler du raisonnement (H5).
- **Jev.** C'est un classifieur zero-shot hébergé, utile comme filtre aux extrêmes. Des alternatives locales exposent la même API. Premier usage proposé : classer les assertions à l'intégration (H4).
- **Ajouts.** Deux axes : l'évaluation (QR7) et la sécurité et la confidentialité (QR9, H7).

## Décisions attendues

1. Valider ou amender les hypothèses H1 à H7 et le modèle v0 ([décision 0002](decisions/0002-modele-en-couches-sur-fichiers.md), proposée).
2. Premier lot d'expériences : E2 seule, ou E2 accompagnée du pilote OmO (E5).
3. Plateformes, modèles, accès API et budget (ordre de grandeur dans le [protocole](2-poc/protocole.md#à-décider-avant-de-lancer)).
4. Typologies de projet de l'agence pour le second scénario, et qui l'écrit (biais d'auteur).
5. Langue des règles pour l'IA : l'anglais aujourd'hui ([décision 0001](decisions/0001-structure-et-conventions.md)).
6. Accès réseau de l'environnement pour la prochaine collecte : arxiv.org, openai.com, metr.org et d'autres sites étaient bloqués.
7. Fournisseurs et comptes autorisés pour des données client (point juridique, [A9](1-etat-de-l-art/a9-securite.md)).

## Points de vigilance

- **Preuves.** La plupart viennent des éditeurs (niveau C) ; plusieurs chiffres n'ont été lus qu'en extrait et doivent être vérifiés avant le papier.
- **Modèles récents.** Aucune mesure indépendante n'existe encore pour les modèles de septembre 2026.
- **Biais d'auteur.** Le scénario et le modèle ont été conçus par le même auteur.
