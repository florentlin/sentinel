# A5 — Adaptation aux modèles

> **QR5** — Comment doser le harness et l'effort de raisonnement selon le modèle et la tâche ?
>
> Revue : 2026-09-23 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md)

## Constats

### Effort de raisonnement

1. **Les fournisseurs ont convergé vers un réglage d'effort discret** : OpenAI de `none` à `xhigh`, Anthropic de `low` à `max`, Gemini de `minimal` à `high`. Ce réglage pilote aussi le nombre d'appels d'outils. Les valeurs par défaut diffèrent : `none` pour GPT-5.1 et 5.2, `medium` pour Opus 5.5, `high` ailleurs. Il faut donc une table de correspondance par modèle, à revoir à chaque changement. [anthropic-effort-doc, openai-gpt5-guides, gemini-thinking-cookbook — C]
2. **L'effet de l'effort dépend de la tâche.**
   - En recherche documentaire, `medium` égale `high` pour 70 à 87 % du coût.
   - En code long, baisser l'effort coûte de 2 à 8 points.
   - Mesure indépendante sur SWE-bench : passer GPT-5.2 en `high` apporte +2,8 points pour 1,9 fois le coût.
   - Tout lancer en effort bas puis relancer les échecs à l'effort par défaut donne le même taux de réussite pour environ la moitié du coût (mesure éditeur). Il faut pour cela un vérificateur (tests).

   [anthropic-cost-doc — C ; swebench-leaderboard — B]
3. **Réfléchir plus longtemps peut dégrader le résultat** : le modèle se laisse distraire, sur-ajuste le cadrage du problème ou dérive vers des corrélations fausses. [gema-2025-inverse, sui-2025-overthinking — A/B]

### Surcharge des prompts

4. **Les guides des éditeurs convergent : l'encadrement hérité nuit aux modèles récents.**
   - OpenAI (GPT-5) : des consignes contradictoires ou vagues sont « more damaging … as it expends reasoning tokens searching for a way to reconcile the contradictions ».
   - OpenAI (Codex) : imposer un plan initial, des préambules ou des points d'étape « can cause the model to stop abruptly ».
   - Anthropic : « CRITICAL: You MUST » provoque un sur-déclenchement des outils. Pour Fable 5.1, « prompts written for prior models are often too prescriptive and reduce output quality ».
   - Coût mesuré : +36 % par tâche avec des prompts de l'ancien modèle ([A4](a4-economie.md)).

   [openai-gpt5-guides, openai-codex-guide, anthropic-prompting-doc, anthropic-cost-doc — C]
5. **Ce mécanisme explique le cas observé avec GPT-5.6 Sol et OmO** : environ 4 h de réflexion avec la surcouche, contre moins d'une heure avec un seul prompt et sans surcouche, pour le même résultat. Une surcouche conçue pour des modèles plus faibles (consignes impératives, plans imposés, délégation systématique) fait dépenser au modèle récent du raisonnement pour concilier ses consignes. C'est une hypothèse plausible et cohérente avec les guides, mais non mesurée (voir [A6](a6-perennite.md)).

### Paysage des modèles (2026-09)

6. **Le paysage est très récent** : Fable 5.1 le 1er septembre, GPT-6 Astra le 3, Opus 5.5 et GPT-6 Sol et Luna le 22. Les prix de milieu de gamme ont baissé : 4/20 $ par million de tokens pour Opus 5.5, 2/10 $ pour Sonnet 5 et GPT-6 Sol. Haiku 4.5 sera retiré au plus tôt le 2026-10-15. [anthropic-models-doc — C ; gpt6-press — D]
7. **Aucune comparaison indépendante fiable n'existe pour les modèles de septembre 2026.** Les données publiques de SWE-bench et de METR s'arrêtent en février 2026. HAL n'est plus mis à jour. Les relevés d'Artificial Analysis se contredisent, et chaque éditeur cite une version différente de Terminal-Bench. [swebench-leaderboard, metr-public, hal — B]
8. **Les modèles ouverts talonnent la frontière, bien moins cher.** En février 2026, sur le même harness, MiniMax M2.5 réussissait 75,8 % des tâches pour 0,073 $ chacune, contre 76,8 % pour Opus 4.5 à 0,754 $. Ils restent une option pour des sous-tâches, si l'hébergement convient aux données client. [swebench-leaderboard — B]

### Routage

9. **Les promesses des routeurs datent de 2024.** RouteLLM annonçait « jusqu'à −85 % » sur des paires de modèles de 2024, sans réplication en 2026. Dans une boucle d'agent, changer de modèle à chaque requête fait perdre le cache, qui est propre à chaque modèle. [ong-2024-routellm — B ; anthropic-cost-doc — C]
10. **Les formes de routage les mieux étayées :**
    - choisir le modèle une fois par tâche ou par session ;
    - escalader l'effort au sein d'un même modèle après un échec vérifiable ;
    - confier des sous-tâches isolées à des sous-agents sur un modèle moins cher ;
    - consulter un conseiller plus capable (advisor tool). Son bénéfice dépend de la fréquence à laquelle le modèle d'exécution le consulte, et il diminue quand ce modèle approche de la frontière.

    [anthropic-advisor-doc, anthropic-cost-doc — C]

### Modèles de décision : Jev et alternatives

11. **Jev (TypeSafe AI, 2026-09-15) est un classifieur zero-shot hébergé.** Il répond à trois types de question avec des probabilités, sans générer de texte : oui/non, choix (jusqu'à 255 options), score. Coût : 0,042 $ par million de tokens en entrée, sortie gratuite, 0,2 à 0,9 s par appel. Le PDG a lui-même accepté la formule « basically a zero-shot classifier ». [typesafe-sdk, jev-press — C/D]
12. **Environ 109 évaluations communautaires en 8 jours convergent.**
    - Il est fort sur des entrées courtes aux étiquettes nettes, faible sur les entrées longues ou floues : 62,6 % contre 81,3 % pour Haiku 4.5 sur 2 000 emails d'hameçonnage.
    - Ses probabilités ne sont fiables qu'aux extrêmes et doivent être recalibrées question par question ; une régression isotone ramène l'erreur de calibration de 0,117 à 0,008.
    - Une instruction injectée d'une ligne fait chuter une tâche de 96,5 % à 26,5 %.
    - Les chiffres « 193× plus rapide, 444× moins cher » le comparent à un grand modèle qui rédige du texte. Face à de petits modèles, l'écart est de 5 à 56 fois en coût.

    [jev-phishing-bench, jev-eval, awesome-jev-robustness — D]
13. **Des alternatives ouvertes à API identique existent déjà** : Laya (ModernBERT, Apache-2.0, 33 ms), kev, Nimble, SemIf et poorjev. S'y ajoutent des solutions classiques : classifieurs légers (SetFit, GLiClass), décodage contraint (XGrammar, Outlines), petits modèles locaux. Leur exécution locale garde les données client chez l'agence. [laya, kev, nimble, semif, setfit, xgrammar — D]
14. **Le bon usage est un filtre aux extrêmes, avec escalade.** Rejet sous un seuil appris, action directe au-dessus d'environ 0,9, cas intermédiaires envoyés à un modèle capable. Une décomposition en questions étroites suivie d'une régression fait passer l'hameçonnage de 62,6 % à 95 %. La formulation des questions pèse plus que le choix du moteur. Ce filtre ne doit jamais servir de seul garde-fou de sécurité. [jev-phishing-bench, ayautomate-jev — D]

### Adapter les prompts à chaque modèle

15. **Deux approches existent.** OmO ajuste ses prompts à la main par famille de modèles. DSPy et GEPA optimisent automatiquement un prompt ou un skill par modèle face à un évaluateur ; les gains annoncés sont ceux du projet. Personne n'a documenté si un même skill se comporte de la même façon d'un modèle à l'autre. [omo, gepa, dspy — D]

## Pour le POC

- **Balayer l'effort par type de tâche** d'agence, et recommencer à chaque nouveau modèle.
- **Traitement « anti-surcharge »** : auditer prompts, skills et `AGENTS.md`, puis mesurer coût et qualité avant et après.
- **Couche de décision :** comparer, à API identique, Jev, une alternative locale (Laya, kev ou SemIf) et un petit modèle. Apprendre deux seuils par question et prévoir toujours une option « aucun / inconnu ». Premier cas d'usage : la classification des assertions dans le protocole d'intégration ([modèle v0](../2-poc/modele-v0.md)).
- **Questions ouvertes :**
  - Quelle part des tâches d'agence est vérifiable automatiquement, condition de l'escalade d'effort ?
  - Les seuils calibrés résistent-ils aux mises à jour silencieuses des modèles ?
