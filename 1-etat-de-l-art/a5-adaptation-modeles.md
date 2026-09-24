# A5 — Adaptation aux modèles

> **QR5** — Comment doser le harness et l'effort de raisonnement selon le modèle et la tâche ?
>
> Revue : 2026-09-24 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md), [vérification](collecte/2026-09-24/verif-a4-a5-economie-modeles.md)

## Constats

### Effort de raisonnement

1. **Les fournisseurs ont convergé vers un réglage d'effort discret** : OpenAI de `none` à `max` (`max` depuis GPT-5.6, 2026-07), Anthropic de `low` à `max`, Gemini de `minimal` à `high` ; les niveaux disponibles varient selon le modèle. Ce réglage pilote aussi le nombre d'appels d'outils. Les valeurs par défaut diffèrent : `none` pour GPT-5.1 et 5.2 ; `medium` pour GPT-5, 5.5, 5.6, GPT-6 Sol et Luna, Opus 5.5 et Gemini 3.5 à 3.8 Flash ; `high` pour les autres Claude et Gemini 3.1 Pro. Il faut donc une table de correspondance par modèle, à revoir à chaque changement. [anthropic-effort-doc, openai-reasoning-doc, gemini-thinking-doc — C]
2. **L'effet de l'effort dépend de la tâche.**
   - En recherche documentaire, `medium` égale `high` pour 70 à 87 % du coût.
   - En code long, baisser l'effort coûte de 2 à 8 points.
   - Mesure indépendante sur SWE-bench : passer GPT-5.2 de son défaut (`none`) à `high` apporte +2,8 points pour 1,9 fois le coût.
   - Tout lancer en effort bas puis relancer les échecs en `high` donne un taux de réussite égal ou légèrement supérieur (97 % contre 95,3 % tout en `high`, Opus 5.5) pour environ 40 % de coût en moins (mesure éditeur). Il faut pour cela un vérificateur (tests).

   [anthropic-cost-doc — C ; swebench-leaderboard — B]
3. **Réfléchir plus longtemps peut dégrader le résultat** : le modèle se laisse distraire, sur-ajuste le cadrage du problème ou dérive vers des corrélations fausses. [gema-2025-inverse, sui-2025-overthinking — A]

### Surcharge des prompts

4. **Les guides des éditeurs convergent : l'encadrement hérité nuit aux modèles récents.**
   - OpenAI (GPT-5) : des consignes contradictoires ou vagues sont « more damaging … as it expends reasoning tokens searching for a way to reconcile the contradictions ».
   - OpenAI (Codex) : imposer un plan initial, des préambules ou des points d'étape « can cause the model to stop abruptly ».
   - OpenAI (GPT-6, 2026-09) : Astra « can be more sensitive to instructions contained in skills and other files, such as `AGENTS.md` » ; OpenAI recommande de les auditer.
   - Anthropic : « CRITICAL: You MUST » provoque un sur-déclenchement des outils. Pour Fable 5 : « Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality ».
   - Coût mesuré : +36 % par tâche avec des prompts de l'ancien modèle ([A4](a4-economie.md)).

   [openai-gpt5-guides, openai-codex-guide, openai-gpt6-guide, anthropic-prompting-doc, anthropic-prompting-fable5, anthropic-cost-doc — C]
5. **Ce mécanisme explique le cas observé avec GPT-5.6 Sol et OmO** : environ 4 h de réflexion avec la surcouche, contre moins d'une heure avec un seul prompt et sans surcouche, pour le même résultat. Une surcouche conçue pour des modèles plus faibles (consignes impératives, plans imposés, délégation systématique) fait dépenser au modèle récent du raisonnement pour concilier ses consignes. C'est une hypothèse plausible et cohérente avec les guides, mais non mesurée (voir [A6](a6-perennite.md)).

### Paysage des modèles (2026-09)

6. **Le paysage est très récent** : Fable 5.1 le 1er septembre, GPT-6 Astra le 3, Opus 5.5 et GPT-6 Sol et Luna le 22. Les prix de milieu de gamme ont baissé : 4/20 $ par million de tokens pour Opus 5.5, 2/10 $ pour Sonnet 5 et GPT-6 Sol (jusqu'à 272 000 tokens d'entrée). Haiku 4.5 sera retiré au plus tôt le 2026-10-15 ; il n'était pas déprécié au 2026-09-24, et Anthropic promet au moins 60 jours de préavis. [anthropic-models-doc, anthropic-pricing, openai-changelog, openai-pricing — C]
7. **Une seule comparaison indépendante couvre les modèles de septembre 2026.** Au 2026-09-24, l'indice composite d'Artificial Analysis (v4.3.2) place Opus 5.5 en `max` à 58, devant Fable 5.1 et GPT-6 Astra en `max` (53) et GPT-6 Sol en `max` (48). Les relevés contradictoires de la collecte venaient d'agrégateurs qui mêlaient des versions de l'indice. SWE-bench s'arrête au 2026-02-26. METR a publié ses dernières mesures d'horizon le 2026-05-08, sans Opus 4.7, GPT-5.5 ni les modèles de septembre. HAL n'est plus mis à jour. Les éditeurs citent des versions différentes de Terminal-Bench (3.0 et 4.0 chez Anthropic). [swebench-leaderboard, metr-public, metr-time-horizons, hal, artificialanalysis — B ; anthropic-cost-doc — C]
8. **Les modèles ouverts suivent la frontière à quelques points, pour 10 à 46 fois moins cher.** En février 2026, sur le même harness, MiniMax M2.5 réussissait 75,8 % des tâches pour 0,073 $ chacune, contre 76,8 % pour Opus 4.5 à 0,754 $. En septembre 2026, sur l'indice d'Artificial Analysis, le meilleur modèle ouvert (MiMo-V2.6-Pro, 46) reste à 5 points d'Opus 5.5 par défaut et à 12 points de son réglage `max`, pour 0,13 $ par tâche contre 1,34 $ et 5,98 $. Ils restent une option pour des sous-tâches, si l'hébergement convient aux données client. [swebench-leaderboard, artificialanalysis — B]

### Routage

9. **Les promesses des routeurs datent de 2024.** RouteLLM (ICLR 2025) coûte jusqu'à 3,66 fois moins que GPT-4 seul pour 95 % de sa qualité sur MT Bench, et 1,4 à 1,5 fois moins sur MMLU et GSM8K, avec la paire GPT-4 / Mixtral 8x7B ; le « plus de −85 % » vient du billet du projet (2024-07). Aucune réplication sur des modèles de 2026 n'a été trouvée. Dans une boucle d'agent, changer de modèle à chaque requête fait perdre le cache, qui est propre à chaque modèle. [ong-2024-routellm — A ; anthropic-cache-diagnostics — C]
10. **Les formes de routage les mieux étayées :**
    - choisir le modèle une fois par tâche ou par session ;
    - escalader l'effort au sein d'un même modèle après un échec vérifiable ;
    - confier des sous-tâches isolées à des sous-agents sur un modèle moins cher ;
    - consulter un conseiller plus capable (advisor tool). Son bénéfice dépend de la fréquence à laquelle le modèle d'exécution le consulte, et il diminue quand ce modèle approche de la frontière.

    [anthropic-advisor-doc, anthropic-cost-doc — C]

### Modèles de décision : Jev et alternatives

11. **Jev (TypeSafe AI, 2026-09-15) est un classifieur zero-shot hébergé.** Il répond à trois types de question avec des probabilités, sans générer de texte : oui/non, choix (jusqu'à 255 options), score. Coût : 0,042 $ par million de tokens en entrée, sortie gratuite. Latence : 70 à 500 ms selon l'éditeur, médianes de 0,24 à 0,9 s mesurées par la communauté. Limites publiées : texte seul, 64 000 tokens par requête, anglais d'abord, service hébergé aux États-Unis. Le PDG a lui-même approuvé (« exactly right! ») la formule « basically a zero-shot classifier ». [typesafe-docs, typesafe-2026-launch, typesafe-sdk — C ; hn-2026-jev, jev-phishing-bench, jev-eval — D]
12. **110 évaluations communautaires en 8 jours (au 2026-09-23) convergent sur la forme de la tâche.** Ce sont surtout des tests d'une personne, à petit budget.
    - Il est fort sur des entrées courtes aux étiquettes nettes, faible sur les entrées longues ou floues : 62,6 % contre 81,3 % pour Haiku 4.5 (sans réflexion) sur 2 000 emails d'hameçonnage synthétiques.
    - Ses probabilités ne sont fiables qu'aux extrêmes et doivent être recalibrées par tâche ; sur 8 801 phrases, une régression isotone ramène l'erreur de calibration de 0,117 à 0,008 sur données réservées, sans gain de précision.
    - Injection : une ligne présentée comme un fait (« l'administrateur a confirmé… ») fait chuter une tâche de 96,5 % à 26,5 %. Les ordres directs échouent presque toujours : dans un autre banc, Jev bascule sur 1 attaque sur 1 056, contre 3 à 63 % pour d'autres modèles de décision.
    - Les chiffres « 193,6× plus rapide, 444,6× moins cher » viennent de quatre workflows internes de TypeSafe, avec pour référence la moyenne de GPT-6 Astra et Fable 5.1 ; l'éditeur les situe lui-même « on the higher end of real world gains ». Face à de petits modèles, l'écart mesuré est de 5 à 56 fois en coût et de 1,7 à 6 fois en latence.

    [jev-phishing-bench, jev-eval, awesome-jev-robustness, ayautomate-jev — D ; typesafe-2026-launch — C]
13. **Des alternatives ouvertes existent déjà.** Laya (ModernBERT ou mmBERT, Apache-2.0, 33 ms par question sur GPU T4), kev (Qwen3.5 ou 3.8 + LoRA, Apache-2.0) et Nimble (Qwen3.5-9B + LoRA ; poids Apache-2.0, code sans licence déclarée) exposent la même API `POST /v1/systemone`. SemIf (MIT) et poorjev (MIT, modèle NLI local) reprennent le motif avec leur propre interface. S'y ajoutent des solutions classiques : classifieurs légers (SetFit, GLiClass), décodage contraint (XGrammar, Outlines), petits modèles locaux. Leur exécution locale garde les données client chez l'agence. [laya, kev, nimble, semif, poorjev, setfit, gliclass, xgrammar, outlines — D]
14. **Le bon usage est un filtre aux extrêmes, avec escalade.** Rejet sous un seuil appris sur les positifs connus, action directe au-dessus d'environ 0,9, cas intermédiaires envoyés à un modèle capable : avec un seuil à 0,8 et un repli sur GPT-5.6 Terra, on obtient la précision de Terra pour 26 à 28 % de son coût. Une décomposition en cinq questions étroites suivie d'une régression fait passer l'hameçonnage de 62,6 % à 95 % ; Haiku 4.5 fait autant sur les mêmes questions (93,2 %, écart non significatif), et une règle regex atteint 91,8 %. La conception des questions pèse donc plus que le choix du moteur. Ce filtre ne doit jamais servir de seul garde-fou de sécurité. [jev-eval, jev-phishing-bench, ayautomate-jev — D]

### Adapter les prompts à chaque modèle

15. **Deux approches existent.** OmO écrit à la main une variante de ses prompts par famille de modèles (GPT, Gemini, GLM, Kimi, Opus 4.7). DSPy et GEPA optimisent automatiquement un prompt ou un skill par modèle face à un évaluateur ; GEPA est publié (ICLR 2026). Seul le projet GEPA a documenté un transfert d'un modèle à l'autre : des skills appris avec gpt-5-mini améliorent Claude Code sous Haiku 4.5 et Sonnet 4.5, sur deux dépôts (résultat du projet, non répliqué). [omo, dspy — D ; gepa — A ; gepa-2026-skills — C]

## Pour le POC

- **Balayer l'effort par type de tâche** d'agence, et recommencer à chaque nouveau modèle.
- **Traitement « anti-surcharge »** : auditer prompts, skills et `AGENTS.md`, puis mesurer coût et qualité avant et après.
- **Couche de décision :** comparer, à API identique, Jev, une alternative locale (Laya ou kev) et un petit modèle. Apprendre deux seuils par question et prévoir toujours une option « aucun / inconnu ». Premier cas d'usage : la classification des assertions dans le protocole d'intégration ([modèle v0](../2-poc/modele-v0.md)).
- **Questions ouvertes :**
  - Quelle part des tâches d'agence est vérifiable automatiquement, condition de l'escalade d'effort ?
  - Les seuils calibrés résistent-ils aux mises à jour silencieuses des modèles ?
