# A6 — Pérennité

> **QR6** — Comment concevoir un dispositif qui reste utile — ou s'efface — quand les modèles progressent ?
>
> Revue : 2026-09-23 · Collecte : [a6-a7 §1–4](collecte/2026-09-23/a6-a7-perennite-evaluation.md), [a2a §Q5](collecte/2026-09-23/a2a-contexte-memoire.md)

## Constats

1. **La valeur d'un composant de harness dépend de sa fonction.**
   - Les **béquilles** compensent une faiblesse du modèle : décomposition imposée, remises à zéro du contexte, vérification exigée par consigne, « sois exhaustif », orchestration multi-agents forcée, personas. Elles perdent leur valeur à chaque génération et peuvent devenir nuisibles.
   - L'**environnement** donne au modèle de quoi agir et se vérifier : outils génériques, tests, sandbox, état persistant, connaissance projet non déductible du code. Il garde sa valeur.

   Anthropic (2026-03) : « Every component in a harness encodes an assumption about what the model can't do on its own ». [anthropic-2026-harness-design, martin-2025-bitter, sutton-2019 — C/D]
2. **Un agent minimal fait presque aussi bien qu'un harness élaboré.** À modèle égal, un agent d'environ 100 lignes, qui n'utilise que bash, se place à 2–4 points du meilleur harness sur SWE-bench Verified. Sur Terminal-Bench, les écarts dus au harness vont de 4,5 à 13,7 points. Le bruit d'infrastructure pèse à lui seul de 1,5 à 6 points : un écart inférieur à 3 points n'est pas concluant. [swebench-leaderboard, miniswe-agent — B ; anthropic-2026-infra-noise — C ; langchain-2026-deepagents — C]
3. **Les harnesses communautaires dérivent quand le modèle change.**
   - Avec GPT-5.6, les règles de planification obligatoires et contradictoires d'OmO provoquent sur-orchestration et sur-planification.
   - Une revue de plan y a tourné 34 fois ; bornée à la main, elle converge en 3 tours.
   - Un CLI autonome trouve plus de défauts que la revue interne d'OmO, pourtant menée avec le modèle le plus fort.
   - BMAD consomme 80 000 à 100 000 tokens par étape ; SuperClaude occupe 32 % du contexte avant toute saisie.

   Le cas GPT-5.6 Sol + OmO (4 h contre moins d'1 h) est cohérent avec ces signalements. Tous sont anecdotiques (n = 1 ou 2) : **aucune comparaison contrôlée « harness lourd contre CLI nu » n'existe.** [omo-issues-2026, bmad-1235, superclaude-299 — D]
4. **Les éditeurs recommandent désormais de retirer l'échafaudage hérité.**
   - Opus 5 : supprimer les consignes de vérification réduit les tokens gaspillés « with no loss in quality ».
   - Fable 5 : les skills écrits pour les modèles précédents « can degrade output quality ».
   - Refaire le réglage d'effort à chaque modèle.
   - Selon des sources secondaires, l'équipe Claude Code aurait retiré plus de 80 % de son prompt système pour Opus 5.

   Ces consignes sont elles-mêmes propres à chaque modèle, donc périssables : Fable 5 recommande un vérificateur à contexte propre, Opus 5 le déconseille. [anthropic-prompting-opus5, anthropic-prompting-fable5, openai-codex-guide — C ; cherny-2026-yc — D]
5. **Une instruction de comportement dure 1 à 2 générations de modèles, soit 2 à 6 mois.**
   - Anthropic a retiré sprints et remises à zéro du contexte entre novembre 2025 et mars 2026.
   - Les prompts d'OmO écrits pour GPT-5.5 ont cassé avec GPT-5.6 en deux mois.
   - OpenAI a publié trois versions majeures entre juillet et septembre 2026.

   Une réévaluation trimestrielle est un minimum. [a6-a7, §4 — C/D]
6. **Les capacités progressent vite, la fiabilité moins.**
   - La durée des tâches que les modèles réussissent une fois sur deux (horizon METR à 50 %) est passée d'environ 1 h début 2025 à 12–15 h en février 2026, avec un intervalle de confiance très large.
   - À 80 % de réussite, cet horizon reste d'environ 1 h (notre estimation sur les données publiques de METR).

   La structure utile est donc celle qui **vérifie**, pas celle qui pilote le raisonnement. [metr-2025-horizon, metr-public — B]
7. **Le harness reste un levier de coût pour les modèles moins chers.** Les gains de harness sont plus grands sur les modèles faibles ou ouverts. Le bénéfice multi-agent disparaît dès qu'un agent seul réussit plus de 45 % des tâches. [kim-2025-scaling, self-harness-2026 — B]
8. **Modèle et harness s'évaluent ensemble.** Le harness de l'éditeur n'est pas forcément le meilleur pour son propre modèle (revendication communautaire sur Terminal-Bench), et METR mesure la frontière avec des harnesses génériques simples. [bustamante-2026-fit — D ; metr-public — B]
9. **Retirer demande autant de méthode qu'ajouter.** Chez Anthropic, les coupes massives ont échoué ; retirer un composant à la fois a fonctionné. La consigne de « tout supprimer tous les 6 mois » est un slogan, pas une méthode. [anthropic-2026-harness-design — C]

## Grille de durabilité

À tester dans le POC. Elle fonde les trois couches du [modèle v0](../2-poc/modele-v0.md).

| Durabilité | Composants |
|---|---|
| **Durable** | Connaissance projet non déductible du code (décisions, conventions, pièges, faits client) ; vérification exécutable (tests, CI, diff visuel) ; environnement (sandbox, CLI, permissions) ; état persistant (git, fichiers de progression) ; observabilité |
| **Semi-durable** | Protocoles de coordination et d'intégration de l'information ; specs pour les grosses fonctionnalités ; sous-agents pour du travail réellement parallèle |
| **Périssable** | Instructions de comportement (« MUST », « sois exhaustif ») ; planification ou revue imposées ; personas ; vérification exigée par consigne ; contournements propres à un modèle ; réglages d'effort |

## Pour le POC

- **Un registre des hypothèses**, une ligne par composant : hypothèse sur la faiblesse du modèle, date, modèle, résultat d'ablation, date de réévaluation.
- **Premier cas pilote :** rejouer le cas GPT-5.6 Sol + OmO contre un prompt unique, avec au moins 3 essais, en comptant les tours de planification et de revue et les sous-agents lancés.
- **Signaux d'alerte à suivre :** tours de planification ou de revue, sous-agents par tâche, part des tokens consommée par le prompt système et les définitions d'outils, délai avant la première modification, rapport entre tokens consommés et diff utile.
- **Question ouverte :** faut-il une configuration par famille de modèles, ou une configuration minimale commune ?
