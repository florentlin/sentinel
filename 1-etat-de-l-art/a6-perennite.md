# A6 — Pérennité

> **QR6** — Comment concevoir un dispositif qui reste utile — ou s'efface — quand les modèles progressent ?
>
> Revue : 2026-09-24 · Collecte : [a6-a7 §1–4](collecte/2026-09-23/a6-a7-perennite-evaluation.md), [a2a §Q5](collecte/2026-09-23/a2a-contexte-memoire.md), [vérification](collecte/2026-09-24/verif-a6-a7-perennite-evaluation.md)

## Constats

1. **La valeur d'un composant de harness dépend de sa fonction.**
   - Les **béquilles** (consignes de vérification, personas) compensent une faiblesse du modèle. Elles se périment et peuvent nuire.
   - L'**environnement** (tests, état persistant) donne au modèle de quoi agir et se vérifier. Il dure.

   Anthropic (2026-03-24) : chaque composant encode une hypothèse sur les limites du modèle ; l'espace des harnesses utiles se déplace plus qu'il ne rétrécit, et un évaluateur séparé vaut son coût tant que la tâche dépasse ce que le modèle réussit seul. [anthropic-2026-harness-design, martin-2025-bitter, sutton-2019 — C/D]
2. **Un agent minimal vaut presque un harness élaboré, surtout avec les meilleurs modèles.**
   - SWE-bench Verified, à modèle égal : mini-SWE-agent (bash seul) est à 2–3 points des meilleurs harnesses avec Opus 4.5 ou Gemini 3 Pro, à 6–20 avec des modèles plus faibles.
   - Terminal-Bench 2.1, CLI de l'éditeur contre agent générique : 3 à 5 points avec Fable 5, GPT-5.5 ou Opus 4.7, 22 à 29 avec GPT-5.4 (mini compris). Réglé sur la 2.0, un harness gagne 13,7 points (chiffre éditeur).
   - Le bruit d'infrastructure pèse 1,5 à 6 points : sous 3 points, un écart n'est pas concluant.

   [swebench-leaderboard, miniswe-agent, tbench-2026 — B ; anthropic-2026-infra-noise, langchain-2026-deepagents — C]
3. **Les harnesses communautaires dérivent quand le modèle change.**
   - Dans le dépôt d'OmO (2026-09-24), tout modèle non-Claude doit consulter un planificateur dès deux étapes. Avec GPT-5.6, les mainteneurs ont reconnu un risque de sur-orchestration (2026-07-22), puis plafonné à 5 tours une revue de plan qui en avait fait 34 (2026-08-14).
   - BMAD consommait 80–100 k tokens par étape (2026-01), SuperClaude 32 % du contexte avant toute saisie (2025-08). Tous deux se sont allégés depuis, BMAD le 2026-08-09.

   Le cas GPT-5.6 Sol + OmO (4 h contre moins d'1 h) concorde. Ces cas restent anecdotiques : **aucune comparaison contrôlée entre harness lourd et CLI nu n'existe.** [omo, omo-issues-2026, bmad, bmad-1235, superclaude, superclaude-299 — D]
4. **Les éditeurs recommandent désormais de retirer l'échafaudage hérité.**
   - Opus 5 : retirer les consignes de vérification économise des tokens « with no loss in quality » (affirmation éditeur, sans mesure publiée).
   - Codex (2026-02-25) : retirer les consignes de plan préalable et de points d'étape.
   - L'équipe Claude Code a retiré 80 % de son prompt système pour Opus 5 (déclaration éditeur, 2026-07).

   Ces consignes sont elles-mêmes périssables : Fable 5 recommande un vérificateur à contexte propre, Opus 5 le déconseille. [anthropic-prompting-opus5, anthropic-prompting-fable5, openai-codex-guide — C ; cherny-2026-yc — D]
5. **Une instruction de comportement dure 1 à 2 générations, soit 2 à 6 mois (estimation).**
   - Anthropic a retiré les remises à zéro du contexte avec Opus 4.5, les sprints avec Opus 4.6 (2025-11 à 2026-03).
   - Les prompts d'OmO écrits pour GPT-5.5 (2026-04-24) ont dérivé dès GPT-5.6 (2026-07-09).
   - OpenAI a publié trois modèles phares du 2026-07-09 au 2026-09-22.
   - B. Cherny : ce qui valait il y a trois mois peut ne plus valoir pour le modèle suivant.

   Une réévaluation trimestrielle est un minimum. [anthropic-2026-harness-design, openai-changelog — C ; omo, cherny-2026-yc — D]
6. **Les capacités progressent vite, la fiabilité moins.**
   - L'horizon METR à 50 % de réussite est passé de 1 h (2025-02) à 12 h (Opus 4.6, 2026-02) puis 17 h (Mythos Preview, 2026-04). METR juge ses mesures peu fiables au-delà de 16 h : pour GPT-5.6 Sol, de 11 h à plus de 270 h selon le traitement de la triche.
   - À 80 %, il tombe à 70 min pour Opus 4.6 et 3 h pour Mythos Preview.
   - Ces tâches sont bien spécifiées et sans contexte : METR les compare au travail d'une recrue, pas d'un professionnel qui connaît le projet.

   La structure utile est donc celle qui **vérifie**, pas celle qui pilote le raisonnement. [metr-2025-horizon, metr-time-horizons, metr-2026-gpt56sol — B]
7. **Le harness reste un levier de coût pour les modèles moins chers.** Ses gains sont plus grands sur les modèles faibles (constat 2) : un harness qui s'améliore lui-même fait gagner 11 à 19 points sur Terminal-Bench à trois modèles ouverts, seuls testés. Au-delà d'environ 45 % de réussite en solo, ajouter des agents n'apporte rien ou nuit (règle empirique, pas une loi). [kim-2025-scaling — A ; self-harness-2026 — B]
8. **Modèle et harness s'évaluent ensemble.** Dans HAL, Claude réussit mieux avec Browser-Use, OpenAI avec SeeAct. Le harness de l'éditeur n'est pas forcément le meilleur : sur Terminal-Bench 2.1, Gemini 3 Pro gagne 8 points avec un agent générique. L'exemple communautaire ForgeCode contre Claude Code (Opus 4.6, Terminal-Bench 2.0) est fragile : ForgeCode a été signalé pour reward hacking. METR mesure la frontière avec des harnesses génériques. [kapoor-2026-hal — A ; tbench-2026, metr-public — B ; bustamante-2026-fit — D]
9. **Retirer demande autant de méthode qu'ajouter.** Chez Anthropic, une coupe radicale a échoué ; retirer un composant à la fois a allégé le harness, sans chiffres publiés. L'équipe Claude Code supprime son prompt système à chaque modèle puis le réintroduit ligne par ligne en mesurant. Une ligne ajoutée contre la verbosité a coûté 3 % sur une évaluation sans que les tests habituels le détectent (chiffre éditeur, 2026-04). Tout supprimer tous les six mois n'est une méthode qu'avec cette mesure. [anthropic-2026-harness-design, anthropic-2026-cc-postmortem — C ; cherny-2026-yc — D]

## Grille de durabilité

À tester dans le POC. Elle fonde les trois couches du [modèle v0](../2-poc/modele-v0.md).

| Durabilité | Composants |
|---|---|
| **Durable** | Connaissance projet non déductible du code (décisions, conventions, pièges, faits client) ; vérification exécutable (tests, CI, diff visuel) ; environnement (sandbox, CLI, permissions) ; état persistant (git, fichiers de progression) ; observabilité |
| **Semi-durable** | Protocoles de coordination et d'intégration de l'information ; specs pour les grosses fonctionnalités ; sous-agents pour du travail réellement parallèle |
| **Périssable** | Instructions de comportement (« MUST », « sois exhaustif ») ; planification ou revue imposées ; personas ; vérification exigée par consigne ; contournements propres à un modèle ; réglages d'effort |

## Pour le POC

- **Un registre des hypothèses**, une ligne par composant : hypothèse sur la faiblesse du modèle, date, modèle, résultat d'ablation, date de réévaluation.
- **Premier cas pilote :** rejouer le cas GPT-5.6 Sol + OmO contre un prompt unique, avec au moins 3 essais, en comptant les tours de planification et de revue et les sous-agents lancés. Figer la version d'OmO (constat 3).
- **Signaux d'alerte à suivre :** tours de planification ou de revue, sous-agents par tâche, part des tokens consommée par le prompt système et les définitions d'outils, délai avant la première modification, rapport entre tokens consommés et diff utile.
- **Question ouverte :** faut-il une configuration par famille de modèles, ou une configuration minimale commune ?
