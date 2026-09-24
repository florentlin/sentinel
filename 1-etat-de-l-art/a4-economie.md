# A4 — Économie

> **QR4** — Quels leviers réduisent tokens, coût et temps à qualité égale ?
>
> Revue : 2026-09-24 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md), [a2a §Q2](collecte/2026-09-23/a2a-contexte-memoire.md), [vérification](collecte/2026-09-24/verif-a4-a5-economie-modeles.md)

Presque toutes les mesures chiffrées viennent des éditeurs, sur leurs propres produits (niveau C). Les rares données indépendantes sont signalées.

## Constats

1. **L'unité pertinente est le coût par tâche réussie** (et sa queue, p90), pas le prix au token.
   - Le nombre d'étapes domine. Sur SWE-bench Verified (2026-02), Haiku 4.5 coûte 5 fois moins cher au token qu'Opus 4.6, mais fait plus de deux fois plus d'appels : il n'est que 1,7 fois moins cher par tâche, pour 9 points de réussite en moins.
   - Les tokenizers diffèrent : Claude 4.7 et suivants comptent environ 30 % de tokens de plus à texte égal (chiffre éditeur).
   - Sur 20 problèmes, 2 représentaient 43 % de la dépense.

   [swebench-leaderboard — B ; anthropic-cost-doc, anthropic-pricing — C]
2. **Le cache de prompt est le seul levier robuste partout.** Il rend les boucles d'agents 2,7 à 5,3 fois moins chères (chiffre éditeur). Lecture : 10 % du prix d'entrée chez Anthropic (5 % sur Opus 5.5, 2,5 % sur Fable 5.1) et chez OpenAI depuis GPT-5.6. Écriture : 1,25 fois ce prix. Condition : préfixe stable, historique en ajout seul, liste d'outils fixe, même modèle toute la session. Effacer des résultats d'outils invalide le cache. Changer l'effort aussi, sauf sur les modèles récents des deux éditeurs (bêta chez Anthropic). [anthropic-cost-doc, anthropic-caching-doc, anthropic-cache-diagnostics, openai-caching-doc, openai-gpt6-guide, manus-2025-context — C]
3. **Plusieurs leviers rapportent bien moins qu'annoncé, y compris chez le même éditeur.**

   | Levier | Annoncé | Mesuré ensuite |
   |---|---|---|
   | Effacement du contexte (context editing) | −84 % de tokens (2025) | +74 % de coût sur les sessions courtes, aucun gain sur les longues (2026) |
   | Recherche d'outils | −85 % de tokens | −45 % de coût avec 502 outils, −20 % avec le serveur MCP GitHub ; précision inchangée |
   | Appels d'outils par programme | −37 % de tokens | −38 % de tokens d'entrée avec 75 outils, mais +8 % de coût sur τ²-bench |
   | Exécution de code via MCP | −98,7 % (scénario illustratif) | Sans MCP, sur un fichier de données : −92 % de coût, 25/25 réussites contre 6/25 |
   | Masquage des anciennes sorties d'outils | — | Coût divisé par deux face à l'agent brut, comme un résumé par LLM ; succès égal ou légèrement supérieur (étude indépendante) |

   [anthropic-2025-contextmgmt, anthropic-cost-doc, anthropic-advanced-tools, anthropic-ptc-doc, anthropic-2025-codeexec-mcp — C ; lindenbauer-2025-complexity — A]
4. **Les définitions d'outils sont un coût fixe à chaque requête.** 58 outils MCP pèsent environ 55 000 tokens ; l'API Cloudflare complète en MCP, 1,17 million. Au-delà d'environ 10 000 tokens, Anthropic conseille le chargement à la demande. Autre voie : exposer l'API sous forme de code. [anthropic-advanced-tools, cloudflare-codemode — C]
5. **La dette de prompt a un coût mesurable.** Sur 44 tickets, des prompts écrits pour Opus 4.8 coûtaient 36 % de plus sur Opus 5, sans gain. Après audit : −14 % et +5 points de précision. Retirer la consigne sur-obéie « vérifie deux fois » réduisait le coût d'environ un tiers. [anthropic-cost-doc — C]
6. **La forme de la sortie compte.** Un mémo en 5 sections coûte 2,8 fois plus qu'une réponse d'une ligne, à précision égale. [anthropic-cost-doc — C]
7. **Le multi-agent n'est pas un levier d'économie.** Il consomme environ 15 fois plus de tokens qu'un chat. Un coordinateur avec des workers moins chers n'a été rentable que sur un travail dépassant une fenêtre de contexte (−47 à −55 % de coût, mais −10 à −12 points) et sur la queue de coût des tâches routinières. Ailleurs, le même modèle seul, en effort plus bas, coûtait moins. Les modèles Claude récents délèguent trop ; GPT-6 Astra pas assez, selon OpenAI. [anthropic-2025-multiagent, anthropic-cost-doc, anthropic-prompting-doc, openai-gpt6-guide — C]
8. **Traitement par lots : −50 %** chez Anthropic et OpenAI, pour les tâches pouvant attendre jusqu'à 24 h. [anthropic-pricing, openai-pricing — C]

## Ordre d'application

Valider chaque levier isolément contre une évaluation. Anthropic recommande environ 50 cas et au moins 5 essais par configuration avant une mise en production. [anthropic-cost-cookbook — C]

1. Architecture pensée pour le cache.
2. Audit anti-surcharge des prompts, skills et `AGENTS.md` : retirer MUST et CRITICAL, préambules imposés, contradictions ([A5](a5-adaptation-modeles.md)).
3. Réglage de l'effort par type de tâche, avec escalade sur échec vérifiable.
4. Outillage MCP : chargement à la demande, exécution de code pour les grosses API.
5. Couche de décision légère pour les micro-décisions ([A5](a5-adaptation-modeles.md)).

## Pour le POC

- **Instrumentation :** journaliser l'usage par requête (entrée non cachée, lecture et écriture de cache, sortie dont le raisonnement), puis agréger par tâche.
- **Mesures :** coût par tâche réussie et p90, taux de cache, tokens fixes des serveurs MCP branchés.
- **Questions ouvertes :**
  - Les gains mesurés par les éditeurs se reproduisent-ils dans des outils tiers et sur nos tâches ?
  - Abonnement ou API pour une agence ? La question touche aussi la confidentialité ([A9](a9-securite.md)).
