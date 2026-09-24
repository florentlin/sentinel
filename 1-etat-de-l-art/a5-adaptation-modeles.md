# A5 — Adaptation aux modèles

> **QR5** — Comment doser le harness et l'effort de raisonnement selon le modèle et la tâche ?
>
> Revue : 2026-09-24 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md), [vérification](collecte/2026-09-24/verif-a4-a5-economie-modeles.md)

## Constats

### Effort de raisonnement

1. **Les fournisseurs ont convergé vers un réglage d'effort discret** : OpenAI de `none` à `max` (`max` depuis GPT-5.6, 2026-07), Anthropic de `low` à `max`, Gemini de `minimal` à `high`, selon le modèle. Ce réglage pilote aussi le nombre d'appels d'outils. Défaut : `none` (GPT-5.1, 5.2), `medium` (GPT-5, 5.5, 5.6, GPT-6 Sol et Luna, Opus 5.5, Gemini 3.5 à 3.8 Flash), `high` (autres Claude, Gemini 3.1 Pro). D'où une table de correspondance par modèle, à tenir à jour. [anthropic-effort-doc, openai-reasoning-doc, gemini-thinking-doc — C]
2. **L'effet de l'effort dépend de la tâche.**
   - En recherche documentaire, `medium` égale `high` pour 70 à 87 % du coût.
   - En code long, baisser l'effort coûte de 2 à 8 points.
   - Sur SWE-bench (mesure indépendante), GPT-5.2 gagne 2,8 points de `none` (défaut) à `high`, pour 1,9 fois le coût.
   - Avec un vérificateur (tests), effort bas puis relance des échecs en `high` : 97 % contre 95,3 % tout en `high`, pour environ 40 % de coût en moins (mesure éditeur).

   [anthropic-cost-doc — C ; swebench-leaderboard — B]
3. **Réfléchir plus longtemps peut dégrader le résultat** : distraction, sur-ajustement au cadrage du problème, corrélations fausses. [gema-2025-inverse, sui-2025-overthinking — A]

### Surcharge des prompts

4. **Les guides des éditeurs convergent : l'encadrement hérité nuit aux modèles récents.**
   - OpenAI (GPT-5) : des consignes contradictoires ou vagues font dépenser du raisonnement à les concilier.
   - OpenAI (Codex) : imposer plan initial, préambules ou points d'étape peut l'arrêter avant la fin.
   - OpenAI (GPT-6, 2026-09) : Astra peut être plus sensible aux skills et à `AGENTS.md`, à auditer.
   - Anthropic : « CRITICAL: You MUST » fait sur-déclencher les outils ; pour Fable 5, les skills hérités sont souvent trop prescriptifs.
   - Coût mesuré : +36 % par tâche avec des prompts de l'ancien modèle ([A4](a4-economie.md)).

   [openai-gpt5-guides, openai-codex-guide, openai-gpt6-guide, anthropic-prompting-doc, anthropic-prompting-fable5, anthropic-cost-doc — C]
5. **Ce mécanisme explique le cas observé avec GPT-5.6 Sol et OmO** : environ 4 h de réflexion avec cette surcouche conçue pour des modèles plus faibles, contre moins d'une heure avec un seul prompt, à résultat égal. Hypothèse cohérente avec les guides, non mesurée ([A6](a6-perennite.md)).

### Paysage des modèles (2026-09)

6. **Le paysage est très récent** : Fable 5.1 (2026-09-01), GPT-6 Astra (2026-09-03), Opus 5.5, GPT-6 Sol et Luna (2026-09-22). Prix de milieu de gamme en baisse, par million de tokens : 4/20 $ pour Opus 5.5, 2/10 $ pour Sonnet 5 et GPT-6 Sol (jusqu'à 272K tokens d'entrée). Haiku 4.5 sera retiré au plus tôt le 2026-10-15, mais sans préavis au 2026-09-24, alors qu'Anthropic en promet au moins 60 jours. [anthropic-models-doc, anthropic-pricing, openai-changelog, openai-pricing — C]
7. **Une seule comparaison indépendante couvre les modèles de septembre 2026.** Au 2026-09-24, l'indice d'Artificial Analysis (v4.3.2) classe en `max` Opus 5.5 (58) devant Fable 5.1 et GPT-6 Astra (53), puis GPT-6 Sol (48). SWE-bench s'arrête au 2026-02-26, METR au 2026-05-08, et HAL n'est plus mis à jour. Les éditeurs citent des versions différentes de Terminal-Bench. [swebench-leaderboard, metr-public, metr-time-horizons, hal, artificialanalysis — B ; anthropic-cost-doc — C]
8. **Les modèles ouverts suivent la frontière à quelques points, pour 10 à 46 fois moins cher.** En 2026-02, sur SWE-bench et le même harness, MiniMax M2.5 réussissait 75,8 % des tâches contre 76,8 % pour Opus 4.5, pour un dixième du coût. En 2026-09, sur l'indice d'Artificial Analysis, le meilleur modèle ouvert est à 5 points d'Opus 5.5 par défaut et à 12 de son `max`, pour 0,13 $ par tâche contre 1,34 $ et 5,98 $. Ils restent une option pour des sous-tâches, si l'hébergement convient aux données client. [swebench-leaderboard, artificialanalysis — B]

### Routage

9. **Les promesses des routeurs datent de 2024.** RouteLLM (ICLR 2025) coûte jusqu'à 3,66 fois moins que GPT-4 seul pour 95 % de sa qualité sur MT Bench, 1,4 à 1,5 fois sur MMLU et GSM8K, avec des modèles de 2024. Pas de réplication trouvée sur des modèles de 2026. En boucle d'agent, changer de modèle à chaque requête fait perdre le cache, propre à chaque modèle. [ong-2024-routellm — A ; anthropic-cache-diagnostics — C]
10. **Les formes de routage les mieux étayées :**
    - choisir le modèle une fois par tâche ou par session ;
    - escalader l'effort du même modèle après un échec vérifiable ;
    - confier des sous-tâches isolées à des sous-agents moins chers ;
    - consulter un conseiller plus capable (advisor tool), utile selon la fréquence de consultation, moins quand l'exécutant approche de la frontière.

    [anthropic-advisor-doc, anthropic-cost-doc — C]

### Modèles de décision : Jev et alternatives

11. **Jev (TypeSafe AI, 2026-09-15) est un classifieur zero-shot hébergé**, description que son PDG accepte. Il renvoie des probabilités (oui/non, choix, score), sans texte. Coût : 0,042 $ par million de tokens en entrée, sortie gratuite. Latence : 70 à 500 ms selon l'éditeur, médianes de 0,24 à 0,9 s mesurées. Limites publiées : texte seul, 64K tokens par requête, anglais d'abord, hébergement aux États-Unis. [typesafe-docs, typesafe-2026-launch, typesafe-sdk — C ; hn-2026-jev, jev-phishing-bench, jev-eval — D]
12. **110 évaluations communautaires (au 2026-09-23) convergent sur la forme de la tâche.** Surtout des tests individuels à petit budget.
    - Fort sur les entrées courtes aux étiquettes nettes, faible sur les longues ou floues : 62,6 % contre 81,3 % pour Haiku 4.5 en hameçonnage.
    - Probabilités fiables seulement aux extrêmes, à recalibrer par tâche : la régression isotone ramène l'erreur de calibration de 0,117 à 0,008, sans gain de précision.
    - Injection : une ligne énonçant un faux fait ramène une tâche de 96,5 % à 26,5 %. Un ordre direct échoue presque toujours : 1 bascule sur 1 056, contre 3 à 63 % pour d'autres modèles de décision.
    - Les chiffres « 193,6× plus rapide, 444,6× moins cher » viennent de quatre workflows internes face à GPT-6 Astra et Fable 5.1, haut de fourchette selon l'éditeur. Mesuré face à de petits modèles : 5 à 56 fois moins cher, 1,7 à 6 fois plus rapide.

    [jev-phishing-bench, jev-eval, awesome-jev-robustness, ayautomate-jev — D ; typesafe-2026-launch — C]
13. **Des alternatives ouvertes existent déjà.** Laya, kev et Nimble exposent la même API `POST /v1/systemone` ; SemIf et poorjev reprennent le motif avec leur propre interface. Options classiques : classifieurs légers (SetFit, GLiClass), décodage contraint (XGrammar, Outlines), petits modèles locaux. Leur exécution locale garde les données client chez l'agence. [laya, kev, nimble, semif, poorjev, setfit, gliclass, xgrammar, outlines — D]
14. **Le bon usage est un filtre aux extrêmes, avec escalade.** Rejet sous un seuil appris, action directe au-dessus d'environ 0,9, cas intermédiaires confiés à un modèle capable : un repli sur GPT-5.6 Terra donne sa précision pour 26 à 28 % de son coût. En hameçonnage, une décomposition en cinq questions étroites, suivie d'une régression, porte Jev de 62,6 % à 95 % et Haiku 4.5 à 93,2 % (écart non significatif) ; une regex atteint 91,8 %. La conception des questions pèse donc plus que le moteur. Ne jamais en faire le seul garde-fou de sécurité. [jev-eval, jev-phishing-bench, ayautomate-jev — D]

### Adapter les prompts à chaque modèle

15. **Deux approches existent.** OmO écrit ses prompts à la main, par famille de modèles. DSPy et GEPA (ICLR 2026) optimisent automatiquement prompts ou skills par modèle face à un évaluateur. Seul le projet GEPA a documenté un transfert entre modèles, non répliqué : des skills appris avec gpt-5-mini améliorent Claude Code sous Haiku 4.5, sur deux dépôts. [omo, dspy — D ; gepa — A ; gepa-2026-skills — C]

## Pour le POC

- **Balayer l'effort par type de tâche** d'agence, et recommencer à chaque nouveau modèle.
- **Traitement « anti-surcharge »** : auditer prompts, skills et `AGENTS.md`, puis mesurer coût et qualité avant et après.
- **Couche de décision :** comparer, à API identique, Jev, une alternative locale (Laya ou kev) et un petit modèle (même décomposition en questions, même calibration). Apprendre deux seuils par question et prévoir toujours une option « aucun / inconnu ». Premier cas d'usage : la classification des assertions dans le protocole d'intégration ([modèle v0](../2-poc/modele-v0.md)).
- **Questions ouvertes :**
  - Quelle part des tâches d'agence est vérifiable automatiquement, condition de l'escalade d'effort ?
  - Les seuils calibrés résistent-ils aux mises à jour silencieuses des modèles ?
