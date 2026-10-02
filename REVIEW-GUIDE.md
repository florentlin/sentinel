# Relecture — base du 2026-09-24

À supprimer une fois la relecture faite ; les décisions prises iront dans `decisions/`.

## Parcours de lecture (environ 30 min)

1. [Synthèse transversale de l'état de l'art](1-state-of-the-art/README.md)
2. [Problématique v1.1](0-framing/problem-statement.md) : hypothèses révisées
3. [Modèle v0](2-poc/model-v0.md), puis le [gabarit](2-poc/template/) pour voir le concret
4. [Scénario](2-poc/scenario/README.md) et sa [vérité terrain](2-poc/scenario/ground-truth/README.md)
5. [Protocole](2-poc/protocol.md) et [banc de capture](2-poc/capture/README.md)

Pour approfondir : les synthèses A1 à A9 ; les notes de `collecte/` sont brutes.

## Depuis la base du 2026-09-23

- **Sources vérifiées.** Avec le réseau ouvert, 501 affirmations ont été relues dans leur source primaire : 59 corrigées, 95 nuancées, 2 infirmées. Le registre passe à 246 sources. Les corrections les plus lourdes :
  - les fichiers d'instructions (`AGENTS.md`) n'ont pas d'effet significatif sur la réussite et coûtent environ 20 % de plus ([A2](1-state-of-the-art/a2-evolving-context.md)) ;
  - le sandbox de Claude Code est désactivé par défaut ([A9](1-state-of-the-art/a9-security.md)) ;
  - l'horizon METR à 80 % de réussite atteint 3 h pour le modèle le plus récent mesuré (2026-04), contre environ 1 h retenu la veille ([A6](1-state-of-the-art/a6-durability.md)) ;
  - seuls Laya, kev et Nimble reprennent l'API de Jev ([A5](1-state-of-the-art/a5-model-adaptation.md)).
- **Confirmations utiles.** Au-delà d'environ 45 % de réussite d'un agent seul, ajouter des agents n'apporte rien (étude désormais publiée). La dérive d'OmO avec GPT-5.6 est documentée dans son propre dépôt.
- **Gabarit testé.** Claude Code, Codex et OpenCode chargent `AGENTS.md` et les 5 skills ; le lien `.claude/skills` est nécessaire pour Claude Code ([capture](2-poc/capture/README.md)).
- **Hypothèses v1.1.** H3, H5 et H7 sont ajustées ([problématique](0-framing/problem-statement.md)).
- **Synthèses resserrées.** Les détails de vérification restent dans les notes de `collecte/2026-09-24/`.

## Ce que l'état de l'art change à l'intention de départ

- **Rôles.** Faire tenir un rôle par agent (PM, dev, QA) n'apporte rien en moyenne. On découpe les agents par contexte ; les rôles restent humains et partagent un état de projet (H1).
- **Harness.** Il faut distinguer les béquilles, périssables, de l'environnement, durable. Le cas GPT-5.6 Sol + OmO correspond à un mécanisme documenté : des consignes impératives et contradictoires font brûler du raisonnement (H5).
- **Jev.** C'est un classifieur zero-shot hébergé aux États-Unis, utile comme filtre aux extrêmes. La formulation des questions compte plus que le moteur ; Laya, kev et Nimble offrent la même API en local. Premier usage proposé : classer les assertions à l'intégration (H4).
- **Ajouts.** Deux axes : l'évaluation (QR7) et la sécurité et la confidentialité (QR9, H7).

## Décisions attendues

1. Valider ou amender les hypothèses H1 à H7 et le modèle v0 ([décision 0002](decisions/0002-layered-file-based-model.md), proposée).
2. Premier lot d'expériences : E2 seule, ou E2 accompagnée du pilote OmO (E5).
3. Plateformes, modèles, accès API et budget (ordre de grandeur dans le [protocole](2-poc/protocol.md#à-décider-avant-de-lancer)).
4. Typologies de projet de l'agence pour le second scénario, et qui l'écrit (biais d'auteur).
5. Langue des règles pour l'IA : l'anglais aujourd'hui ([décision 0001](decisions/0001-structure-and-conventions.md)).
6. Fournisseurs et comptes autorisés pour des données client, dont la résidence UE selon le cloud (point juridique, [A9](1-state-of-the-art/a9-security.md)).

## Points de vigilance

- **Preuves.** Plus de la moitié des sources sont des documents officiels non évalués, surtout d'éditeurs (niveau C). Les chiffres de 2026 sont surtout des chiffres éditeurs.
- **Modèles récents.** Seul l'indice d'Artificial Analysis compare les modèles sortis le 2026-09-22.
- **Agents.** Collecte, vérification et resserrement ont été faits par des agents. Contrôler un échantillon d'affirmations contre les notes de vérification avant le papier.
- **Biais d'auteur.** Le scénario et le modèle ont été conçus par le même auteur.
