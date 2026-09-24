# A5 — Adaptation aux modèles

> **QR5** — Comment doser le harness et l'effort de raisonnement selon le modèle et la tâche ?
>
> Revue : 2026-09-24 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md), [vérification](collecte/2026-09-24/verif-a4-a5-economie-modeles.md)

## Constats

### Effort de raisonnement

1. **Les fournisseurs ont convergé vers un réglage d'effort discret** : OpenAI de `none` à `max` (`max` depuis GPT-5.6, 2026-07), Anthropic de `low` à `max`, Gemini de `minimal` à `high`. Ce réglage pilote aussi le nombre d'appels d'outils. Niveaux et défaut varient selon le modèle. Défaut : `none` (GPT-5.1, 5.2), `medium` (GPT-5, 5.5, 5.6, GPT-6 Sol et Luna, Opus 5.5, Gemini 3.5 à 3.8 Flash), `high` (autres Claude, Gemini 3.1 Pro). D'où une table par modèle, à revoir à chaque changement. [anthropic-effort-doc, openai-reasoning-doc, gemini-thinking-doc — C]
2. **L'effet de l'effort dépend de la tâche.**
   - En recherche documentaire, `medium` égale `high` pour 70 à 87 % du coût.
   - En code long, baisser l'effort coûte de 2 à 8 points.
   - Sur SWE-bench (mesure indépendante), GPT-5.2 gagne 2,8 points de `none` (son défaut) à `high`, pour 1,9 fois le coût.
   - Avec un vérificateur (tests), tout lancer en effort bas puis relancer les échecs en `high` donne 97 % de réussite contre 95,3 % tout en `high`, pour environ 40 % de coût en moins (mesure éditeur).

   [anthropic-cost-doc — C ; swebench-leaderboard — B]
3. **Réfléchir plus longtemps peut dégrader le résultat** : le modèle se laisse distraire, sur-ajuste le cadrage du problème ou dérive vers des corrélations fausses. [gema-2025-inverse, sui-2025-overthinking — A]

### Surcharge des prompts

4. **Les guides des éditeurs convergent : l'encadrement hérité nuit aux modèles récents.**
   - OpenAI (GPT-5) : des consignes contradictoires ou vagues font dépenser du raisonnement à les concilier.
   - OpenAI (Codex) : imposer plan initial, préambules ou points d'étape peut arrêter le modèle avant la fin.
   - OpenAI (GPT-6, 2026-09) : Astra peut être plus sensible aux skills et à `AGENTS.md`, à auditer.
   - Anthropic : « CRITICAL: You MUST » fait sur-déclencher les outils ; les skills écrits pour les modèles précédents sont souvent trop prescriptifs pour Fable 5 et peuvent dégrader le résultat.
   - Coût mesuré : +36 % par tâche avec des prompts de l'ancien modèle ([A4](a4-economie.md)).

   [openai-gpt5-guides, openai-codex-guide, openai-gpt6-guide, anthropic-prompting-doc, anthropic-prompting-fable5, anthropic-cost-doc — C]
5. **Ce mécanisme explique le cas observé avec GPT-5.6 Sol et OmO** : environ 4 h de réflexion avec cette surcouche conçue pour des modèles plus faibles, contre moins d'une heure avec un seul prompt, pour le même résultat. Hypothèse cohérente avec les guides, mais non mesurée (voir [A6](a6-perennite.md)).

### Paysage des modèles (2026-09)

6. **Le paysage est très récent** : Fable 5.1 (2026-09-01), GPT-6 Astra (2026-09-03), Opus 5.5, GPT-6 Sol et Luna (2026-09-22). Les prix de milieu de gamme ont baissé : 4/20 $ par million de tokens pour Opus 5.5, 2/10 $ pour Sonnet 5 et GPT-6 Sol (jusqu'à 272K tokens d'entrée). Haiku 4.5 sera retiré au plus tôt le 2026-10-15 ; il n'était pas déprécié au 2026-09-24, et Anthropic promet au moins 60 jours de préavis. [anthropic-models-doc, anthropic-pricing, openai-changelog, openai-pricing — C]
7. **Une seule comparaison indépendante couvre les modèles de septembre 2026.** Au 2026-09-24, l'indice composite d'Artificial Analysis (v4.3.2) classe en `max` Opus 5.5 (58) devant Fable 5.1 et GPT-6 Astra (53), puis GPT-6 Sol (48). SWE-bench s'arrête au 2026-02-26, METR au 2026-05-08, et HAL n'est plus mis à jour. Les éditeurs citent des versions différentes de Terminal-Bench. [swebench-leaderboard, metr-public, metr-time-horizons, hal, artificialanalysis — B ; anthropic-cost-doc — C]
8. **Les modèles ouverts suivent la frontière à quelques points, pour 10 à 46 fois moins cher.** Sur SWE-bench (2026-02, même harness), MiniMax M2.5 réussit 75,8 % à 0,073 $ par tâche, contre 76,8 % à 0,754 $ pour Opus 4.5. Sur l'indice d'Artificial Analysis (2026-09-24), le meilleur modèle ouvert est à 5 points d'Opus 5.5 par défaut et à 12 de son `max`, pour 0,13 $ contre 1,34 $ et 5,98 $. Ils restent une option pour des sous-tâches, si l'hébergement convient aux données client. [swebench-leaderboard, artificialanalysis — B]

### Routage

9. **Les promesses des routeurs datent de 2024.** RouteLLM (ICLR 2025) coûte jusqu'à 3,66 fois moins que GPT-4 seul pour 95 % de sa qualité sur MT Bench, et 1,4 à 1,5 fois moins sur MMLU et GSM8K, avec des modèles de 2024. Aucune réplication sur des modèles de 2026 n'a été trouvée. Dans une boucle d'agent, changer de modèle à chaque requête fait perdre le cache, propre à chaque modèle. [ong-2024-routellm — A ; anthropic-cache-diagnostics — C]
10. **Les formes de routage les mieux étayées :**
    - choisir le modèle une fois par tâche ou par session ;
    - escalader l'effort du même modèle après un échec vérifiable ;
    - confier des sous-tâches isolées à des sous-agents sur un modèle moins cher ;
    - consulter un conseiller plus capable (advisor tool), dont le bénéfice dépend de la fréquence de consultation et baisse quand le modèle d'exécution approche de la frontière.

    [anthropic-advisor-doc, anthropic-cost-doc — C]

### Modèles de décision : Jev et alternatives

11. **Jev (TypeSafe AI, 2026-09-15) est un classifieur zero-shot hébergé.** Il répond à trois types de question par des probabilités, sans générer de texte : oui/non, choix, score. Coût : 0,042 $ par million de tokens en entrée, sortie gratuite. Latence : 70 à 500 ms selon l'éditeur, 0,24 à 0,9 s en médiane selon la communauté. Limites publiées : texte seul, 64K tokens par requête, anglais d'abord, hébergement aux États-Unis. Son PDG approuve la formule « basically a zero-shot classifier ». [typesafe-docs, typesafe-2026-launch, typesafe-sdk — C ; hn-2026-jev, jev-phishing-bench, jev-eval — D]
12. **110 évaluations communautaires (au 2026-09-23) convergent sur la forme de la tâche.** Surtout des tests individuels à petit budget.
    - Fort sur les entrées courtes aux étiquettes nettes, faible sur les longues ou floues : 62,6 % contre 81,3 % pour Haiku 4.5 sur des emails d'hameçonnage synthétiques.
    - Probabilités fiables seulement aux extrêmes, à recalibrer par tâche : la régression isotone ramène l'erreur de calibration de 0,117 à 0,008, sans gain de précision.
    - Injection : une ligne énonçant un faux fait ramène une tâche de 96,5 % à 26,5 %. Un ordre direct échoue presque toujours : 1 bascule sur 1 056, contre 3 à 63 % pour d'autres modèles de décision.
    - Les « 193,6× plus rapide, 444,6× moins cher » de l'éditeur viennent de quatre workflows internes face à GPT-6 Astra et Fable 5.1, un haut de fourchette selon lui. Face à de petits modèles, l'écart mesuré est de 5 à 56 fois en coût et de 1,7 à 6 fois en latence.

    [jev-phishing-bench, jev-eval, awesome-jev-robustness, ayautomate-jev — D ; typesafe-2026-launch — C]
13. **Des alternatives ouvertes existent déjà.** Laya, kev et Nimble (code sans licence) exposent la même API `POST /v1/systemone` ; SemIf et poorjev reprennent le motif avec leur propre interface. S'y ajoutent des solutions classiques : classifieurs légers (SetFit, GLiClass), décodage contraint (XGrammar, Outlines), petits modèles locaux. Leur exécution locale garde les données client chez l'agence. [laya, kev, nimble, semif, poorjev, setfit, gliclass, xgrammar, outlines — D]
14. **Le bon usage est un filtre aux extrêmes, avec escalade.** Rejet sous un seuil appris, action directe au-dessus d'environ 0,9, cas intermédiaires confiés à un modèle capable : un repli sur GPT-5.6 Terra donne sa précision pour 26 à 28 % de son coût. En hameçonnage, décomposer en cinq questions étroites puis régresser fait passer de 62,6 % à 95 % ; Haiku 4.5 fait autant sur les mêmes questions (93,2 %, écart non significatif), une règle regex 91,8 %. La conception des questions pèse donc plus que le choix du moteur. Ce filtre ne doit jamais servir de seul garde-fou de sécurité. [jev-eval, jev-phishing-bench, ayautomate-jev — D]

### Adapter les prompts à chaque modèle

15. **Deux approches existent.** OmO écrit ses prompts à la main, par famille de modèles. DSPy et GEPA (ICLR 2026) optimisent automatiquement un prompt ou un skill par modèle face à un évaluateur. Seul le projet GEPA a documenté un transfert entre modèles, non répliqué : des skills appris avec gpt-5-mini améliorent Claude Code sous Haiku 4.5, sur deux dépôts. [omo, dspy — D ; gepa — A ; gepa-2026-skills — C]

## Pour le POC

- **Balayer l'effort par type de tâche** d'agence, et recommencer à chaque nouveau modèle.
- **Traitement « anti-surcharge »** : auditer prompts, skills et `AGENTS.md`, puis mesurer coût et qualité avant et après.
- **Couche de décision :** comparer, à API identique, Jev, une alternative locale (Laya ou kev) et un petit modèle (même décomposition en questions, même calibration). Apprendre deux seuils par question et prévoir toujours une option « aucun / inconnu ». Premier cas d'usage : la classification des assertions dans le protocole d'intégration ([modèle v0](../2-poc/modele-v0.md)).
- **Questions ouvertes :**
  - Quelle part des tâches d'agence est vérifiable automatiquement, condition de l'escalade d'effort ?
  - Les seuils calibrés résistent-ils aux mises à jour silencieuses des modèles ?
