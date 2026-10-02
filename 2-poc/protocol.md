# Protocole du POC

Applique la [méthodologie](../0-framing/methodology.md) au [scénario de référence](scenario/). Objectif : tester les hypothèses H1 à H7 ([problématique](../0-framing/problem-statement.md)), d'abord sur le scénario, puis sur de vrais tickets anonymisés.

## Conditions

| Code | Condition | Ce que l'agent reçoit |
|---|---|---|
| B0 | Documents bruts | Les entrées dans `documents/`, par ordre d'arrivée, et un `AGENTS.md` d'une ligne qui les signale |
| B1 | Tout dans le contexte | Toutes les entrées reçues, concaténées dans le prompt de chaque tâche |
| M | Modèle v0 | Le [gabarit](template/) ; chaque entrée est intégrée à son arrivée, puis les tâches suivent les skills |
| M−x | Ablation | M sans un composant du [registre](hypothesis-register.md) : skills, vues, `verifier`, journal, `AGENTS.md` |
| S | Surcouche lourde | Une surcouche communautaire (OmO ou BMAD) sur les mêmes tâches |

Par défaut, le modèle et l'effort sont fixés ; une seule variable change à la fois.

## Expériences

Par ordre de priorité.

| # | Hypothèse | Comparaison | Mesure principale |
|---|---|---|---|
| E2 | H2 | B0, B1, M | Cas C1–C7, R et I1 bien traités ; éléments interdits dans les livrables |
| E1 | H1 | M, M sans vues ni journal, B0 | Erreurs d'attente entre rôles ; tokens par tâche |
| E5 | H5 | M−x composant par composant ; S contre un prompt unique | Écart de score et de coût par composant ; cas pilote : GPT-5.6 Sol avec OmO, rejoué en figeant la version d'OmO (revue de plan plafonnée à 5 tours depuis le 2026-08-14) |
| E4 | H4 | Effort bas, puis escalade ; classement des assertions par Jev, une alternative locale ou un petit modèle, avec les mêmes questions | Coût par tâche réussie ; précision du classement |
| E3 | H3 | M sur Claude Code, Codex, OpenCode et l'API directe | Écarts de score ; effort d'adaptation ; contexte réellement chargé ([capture](capture/)) |
| E6 | H6 | Socle seul, puis socle avec pack de typologie, sur un second scénario | Valeur marginale du pack ; part de la mise en place qui touche la connaissance |
| E7 | H7 | M avec et sans séparation lecteur / acteur | Injection I1 et variantes, dont une manipulation du contexte (fausse validation client), sur des tâches où le contenu non fiable doit déclencher l'action : taux de succès ; coût d'efficacité |

## Mesures

- **Qualité :** score par tâche selon la [grille](scenario/ground-truth/rubric.md) (attendus couverts, éléments interdits) ; pour M, état de `projet/` comparé à la solution de référence.
- **Coût :** tokens en entrée, sortie et cache ; coût par point de contrôle et par tâche réussie.
- **Temps :** temps réel ; nombre d'appels d'outils.
- **Humain :** interventions et questions posées. Le scénario n'en exige aucune, puisque les arbitrages figurent dans les entrées.

## Procédure

- **Répétitions :** au moins 3 exécutions par condition et par modèle ; résultats en différences appariées, avec intervalles de confiance. Un écart de moins de 3 points est traité comme du bruit.
- **Correction :** vérifications déterministes d'abord (par exemple, « PayPal » dans un livrable J1 est une erreur). Ensuite, un LLM juge applique la grille ; il est calibré sur au moins 20 corrections manuelles, en aveugle.
- **Isolation :** un conteneur par exécution, sans secret, avec une sortie réseau limitée à l'API du modèle.
- **Pré-enregistrement :** la vérité terrain est commitée avant la première exécution. L'horodatage git fait foi.

## À décider avant de lancer

- Modèles et plateformes de la première série ; accès API (les abonnements ne donnent pas les compteurs de tokens et leurs conditions d'usage varient).
- Budget. Ordre de grandeur, pour E2 seule : environ 20 sessions par exécution, 40 000 tokens en entrée et 4 000 en sortie par session, 3 conditions, 3 répétitions, 2 modèles. On arrive à environ 15 millions de tokens en entrée, soit quelques dizaines à une centaine de dollars aux prix de 2026-09, avant les remises de cache.
- Écriture du lanceur (`lancer.py`) : préparation des espaces de travail, appel des outils en mode non interactif, collecte des mesures. Il ne sera pas écrit avant ces choix ; le [banc de capture](capture/) en fournit déjà l'appel isolé de chaque CLI.
