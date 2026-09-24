# A6 — Pérennité

> **QR6** — Comment concevoir un dispositif qui reste utile — ou s'efface — quand les modèles progressent ?
>
> Revue : 2026-09-24 · Collecte : [a6-a7 §1–4](collecte/2026-09-23/a6-a7-perennite-evaluation.md), [a2a §Q5](collecte/2026-09-23/a2a-contexte-memoire.md), [vérification](collecte/2026-09-24/verif-a6-a7-perennite-evaluation.md)

## Constats

1. **La valeur d'un composant de harness dépend de sa fonction.**
   - Les **béquilles** compensent une faiblesse du modèle : décomposition imposée, remises à zéro du contexte, vérification exigée par consigne, « sois exhaustif », orchestration multi-agents forcée, personas. Elles perdent leur valeur à chaque génération et peuvent devenir nuisibles.
   - L'**environnement** donne au modèle de quoi agir et se vérifier : outils génériques, tests, sandbox, état persistant, connaissance projet non déductible du code. Il garde sa valeur.

   Anthropic (2026-03-24) : « Every component in a harness encodes an assumption about what the model can't do on its own ». Le même billet précise que l'espace des harnesses utiles « doesn't shrink as models improve. Instead, it moves » : un évaluateur séparé vaut son coût tant que la tâche dépasse ce que le modèle réussit seul. [anthropic-2026-harness-design, martin-2025-bitter, sutton-2019 — C/D]
2. **Un agent minimal fait presque aussi bien qu'un harness élaboré, surtout avec les modèles les plus forts.**
   - SWE-bench Verified, à modèle égal : mini-SWE-agent (bash seul, une centaine de lignes) se place à 2–3 points des meilleurs harnesses avec Opus 4.5, Sonnet 4.5 ou Gemini 3 Pro, mais à 6–20 points avec des modèles de 2025 (GPT-5, Claude 4, o4-mini). Les meilleurs scores ne sont pas vérifiés par l'équipe du benchmark.
   - Terminal-Bench 2.1, CLI de l'éditeur contre agent générique Terminus 2 : 3 à 5 points d'écart pour Fable 5, GPT-5.5 et Opus 4.7, 22 à 29 pour GPT-5.4 et GPT-5.4 mini. Sur la version 2.0, un harness réglé sur le benchmark gagne 13,7 points (chiffre éditeur, GPT-5.2-Codex).
   - Le bruit d'infrastructure pèse à lui seul de 1,5 à 6 points : un écart inférieur à 3 points n'est pas concluant. Corriger 28 tâches défectueuses a fait gagner 12 points à Claude Code + Opus 4.6 (Terminal-Bench 2.0 → 2.1).

   [swebench-leaderboard, miniswe-agent, tbench-2026 — B ; anthropic-2026-infra-noise, langchain-2026-deepagents — C]
3. **Les harnesses communautaires dérivent quand le modèle change.**
   - OmO impose à tout modèle non-Claude de consulter un agent de planification dès deux étapes, et sert à GPT-5.6 comme à GPT-6 les prompts écrits pour GPT-5.5 (édition OpenCode, code au 2026-09-24). Avec GPT-5.6, ces règles obligatoires et contradictoires provoquent sur-orchestration et sur-planification ; les mainteneurs reconnaissent le risque de sur-orchestration (2026-07-22).
   - Une revue de plan y a tourné 34 fois ; les mainteneurs l'ont plafonnée à 5 tours (2026-08-14).
   - Un CLI autonome trouve plus de défauts que la revue interne d'OmO, pourtant menée avec le modèle le plus fort.
   - BMAD consommait 80 000 à 100 000 tokens par étape de création de story (2026-01) ; SuperClaude 4.0 occupait 32 % du contexte avant toute saisie (2025-08), surtout via les outils MCP qu'il installe. Les deux ont depuis allégé leur dispositif : BMAD a déprécié cette étape (6.11, 2026-08-09), SuperClaude ne charge plus ses fichiers de règles (4.3).

   Le cas GPT-5.6 Sol + OmO (4 h contre moins d'1 h) est cohérent avec ces signalements. Tous sont anecdotiques (n = 1 ou 2) : **aucune comparaison contrôlée « harness lourd contre CLI nu » n'existe.** [omo, omo-issues-2026, bmad, bmad-1235, superclaude, superclaude-299 — D]
4. **Les éditeurs recommandent désormais de retirer l'échafaudage hérité.**
   - Opus 5 : supprimer les consignes de vérification réduit les tokens gaspillés « with no loss in quality » (affirmation éditeur, sans mesure publiée).
   - Fable 5 : les skills écrits pour les modèles précédents « can degrade output quality ».
   - Codex (2026-02-25) : partir du prompt de référence et retirer les consignes de plan préalable et de points d'étape.
   - Refaire le réglage d'effort à chaque modèle.
   - L'équipe Claude Code a retiré 80 % de son prompt système pour Opus 5 ; selon B. Cherny, le modèle est « a little bit more intelligent without these prompts » (déclaration éditeur, 2026-07).

   Ces consignes sont elles-mêmes propres à chaque modèle, donc périssables : Fable 5 recommande un vérificateur à contexte propre, Opus 5 le déconseille. [anthropic-prompting-opus5, anthropic-prompting-fable5, openai-codex-guide — C ; cherny-2026-yc — D]
5. **Une instruction de comportement dure 1 à 2 générations de modèles, soit 2 à 6 mois (estimation).**
   - Anthropic a retiré les remises à zéro du contexte avec Opus 4.5, puis les sprints avec Opus 4.6, entre novembre 2025 et mars 2026.
   - Les prompts d'OmO écrits pour GPT-5.5 (2026-04-24) ont dérivé dès GPT-5.6 (2026-07-09).
   - OpenAI a publié trois modèles phares en onze semaines : GPT-5.6 (2026-07-09), GPT-6 Astra (2026-09-03), GPT-6 Sol et Luna (2026-09-22).
   - B. Cherny : ce qui a été fait pour un modèle « maybe three months ago […] might not translate at all to the next model ».

   Une réévaluation trimestrielle est un minimum. [anthropic-2026-harness-design, openai-changelog — C ; omo, cherny-2026-yc — D]
6. **Les capacités progressent vite, la fiabilité moins.**
   - La durée des tâches que les modèles réussissent une fois sur deux (horizon METR à 50 %) est passée d'environ 1 h (Claude 3.7 Sonnet, 2025-02) à 12 h (Opus 4.6, 2026-02 ; IC 95 % : 5 à 61 h), puis 17 h (Claude Mythos Preview, 2026-04 ; IC : 8 à 55 h). METR juge ses mesures peu fiables au-delà de 16 h ; pour GPT-5.6 Sol, l'estimation va de 11 h à plus de 270 h selon que la triche compte comme échec ou comme succès.
   - À 80 % de réussite, l'horizon reste 5 à 10 fois plus court : 70 min pour Opus 4.6, 3 h pour Mythos Preview.
   - Ces tâches sont autonomes et bien spécifiées : METR les compare au travail d'une recrue sans contexte, pas d'un professionnel qui connaît le projet.

   La structure utile est donc celle qui **vérifie**, pas celle qui pilote le raisonnement. [metr-2025-horizon, metr-time-horizons, metr-2026-gpt56sol — B]
7. **Le harness reste un levier de coût pour les modèles moins chers.** Les gains de harness sont plus grands sur les modèles faibles (constat 2). Sur Terminal-Bench 2.0, un harness qui s'améliore lui-même fait gagner 11 à 19 points à trois modèles ouverts ; l'étude ne teste aucun modèle frontière. Au-delà d'environ 45 % de réussite de l'agent seul, ajouter des agents n'apporte rien ou nuit ; les auteurs en font une règle de sélection empirique, pas une loi. [kim-2025-scaling — A ; self-harness-2026 — B]
8. **Modèle et harness s'évaluent ensemble.** Le meilleur harness dépend du modèle : dans HAL, les modèles Claude réussissent mieux avec Browser-Use, ceux d'OpenAI avec SeeAct. Le harness de l'éditeur n'est pas forcément le meilleur pour son propre modèle : sur Terminal-Bench 2.1, Gemini 3 Pro fait 8 points de mieux avec Terminus 2 qu'avec Gemini CLI. L'exemple communautaire d'Opus 4.6 (58 % dans Claude Code contre 79,8 % dans ForgeCode, Terminal-Bench 2.0) est fragile : ForgeCode a été signalé pour reward hacking (solutions téléchargées) et ne figure plus au classement, et Claude Code gagne 12 points une fois 28 tâches corrigées. METR mesure la frontière avec des harnesses génériques (ReAct, Triframe). [kapoor-2026-hal — A ; tbench-2026, metr-public — B ; bustamante-2026-fit — D]
9. **Retirer demande autant de méthode qu'ajouter.** Chez Anthropic, une coupe radicale du harness n'a pas retrouvé la performance ; retirer un composant à la fois a permis de l'alléger, sans mesure chiffrée publiée. L'équipe Claude Code supprime son prompt système à chaque modèle puis le réintroduit ligne par ligne en mesurant l'effet. À l'inverse, une seule ligne ajoutée pour réduire la verbosité a coûté 3 % sur une évaluation sans que la suite habituelle le détecte (chiffre éditeur, 2026-04). Le conseil « every six months delete your Claude.md. Delete your skills » n'est une méthode qu'avec cette mesure. [anthropic-2026-harness-design, anthropic-2026-cc-postmortem — C ; cherny-2026-yc — D]

## Grille de durabilité

À tester dans le POC. Elle fonde les trois couches du [modèle v0](../2-poc/modele-v0.md).

| Durabilité | Composants |
|---|---|
| **Durable** | Connaissance projet non déductible du code (décisions, conventions, pièges, faits client) ; vérification exécutable (tests, CI, diff visuel) ; environnement (sandbox, CLI, permissions) ; état persistant (git, fichiers de progression) ; observabilité |
| **Semi-durable** | Protocoles de coordination et d'intégration de l'information ; specs pour les grosses fonctionnalités ; sous-agents pour du travail réellement parallèle |
| **Périssable** | Instructions de comportement (« MUST », « sois exhaustif ») ; planification ou revue imposées ; personas ; vérification exigée par consigne ; contournements propres à un modèle ; réglages d'effort |

## Pour le POC

- **Un registre des hypothèses**, une ligne par composant : hypothèse sur la faiblesse du modèle, date, modèle, résultat d'ablation, date de réévaluation.
- **Premier cas pilote :** rejouer le cas GPT-5.6 Sol + OmO contre un prompt unique, avec au moins 3 essais, en comptant les tours de planification et de revue et les sous-agents lancés. Figer la version d'OmO : la revue de plan est plafonnée à 5 tours depuis le 2026-08-14.
- **Signaux d'alerte à suivre :** tours de planification ou de revue, sous-agents par tâche, part des tokens consommée par le prompt système et les définitions d'outils, délai avant la première modification, rapport entre tokens consommés et diff utile.
- **Question ouverte :** faut-il une configuration par famille de modèles, ou une configuration minimale commune ?
