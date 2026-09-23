# A4 — Économie

> **QR4** — Quels leviers réduisent tokens, coût et temps à qualité égale ?
>
> Revue : 2026-09-23 · Collecte : [a4-a5](collecte/2026-09-23/a4-a5-tokens-modeles-routage.md), [a2a §Q2](collecte/2026-09-23/a2a-contexte-memoire.md)

Presque toutes les mesures chiffrées de ce domaine sont publiées par les éditeurs sur leurs propres produits (niveau C). Les données indépendantes sont rares ; elles sont signalées.

## Constats

1. **L'unité pertinente est le coût par tâche réussie** (et sa queue, p90), pas le prix au token.
   - Le nombre d'étapes domine. Haiku 4.5 coûte 5 fois moins cher au token qu'Opus 4.6, mais fait deux fois plus d'appels : il n'est que 1,7 fois moins cher par tâche, pour 9 points de réussite en moins.
   - Les tokenizers diffèrent : Claude 4.7 et suivants comptent environ 30 % de tokens en plus pour un même texte.
   - Sur une série de 20 problèmes, 2 problèmes représentaient 43 % de la dépense.

   [swebench-leaderboard — B ; anthropic-cost-doc — C]
2. **Le cache de prompt est le seul levier robuste partout.** Il rend les boucles d'agents 2,7 à 5,3 fois moins chères, avec des remises de 90 % en lecture. Condition : une architecture pensée pour le cache — préfixe stable, historique en ajout seul, liste d'outils fixe, pas de changement de modèle en cours de session. Changer l'effort ou effacer des résultats d'outils invalide le cache. [anthropic-cost-doc, anthropic-caching-doc, openai-caching-cookbook, manus-2025-context — C]
3. **Plusieurs leviers rapportent bien moins qu'annoncé, y compris chez le même éditeur.**

   | Levier | Annoncé | Mesuré ensuite |
   |---|---|---|
   | Effacement du contexte (context editing) | −84 % de tokens (2025) | +74 % de coût sur les sessions courtes, aucun gain sur les longues (2026) |
   | Recherche d'outils | −85 % de tokens | −45 % de coût, et seulement avec 502 outils |
   | Appels d'outils par programme | −37 % de tokens | −24 % |
   | Exécution de code via MCP | −98,7 % (scénario illustratif) | −92 % de coût et 25/25 réussites contre 6/25 sur des fichiers de données |
   | Masquage des anciennes sorties d'outils | — | Même taux de succès qu'un résumé par LLM, pour moitié moins cher (étude indépendante) |

   [anthropic-2025-contextmgmt, anthropic-cost-doc, anthropic-advanced-tools, anthropic-2025-codeexec-mcp, lindenbauer-2025-complexity — A/C]
4. **Les définitions d'outils sont un coût fixe à chaque requête.** 58 outils MCP représentent environ 55 000 tokens. L'API Cloudflare complète exposée en MCP en représente 1,17 million. Au-delà d'environ 10 000 tokens de définitions, il faut les charger à la demande ou exposer une API sous forme de code. [anthropic-advanced-tools, cloudflare-codemode — C]
5. **La dette de prompt a un coût mesurable.** Des prompts écrits pour le modèle précédent coûtaient 36 % de plus par ticket sur le nouveau, sans gain. Après audit : 14 % de moins et 5 points de précision en plus. Retirer une consigne sur-obéie comme « vérifie deux fois » réduisait le coût d'environ un tiers. [anthropic-cost-doc — C]
6. **La forme de la sortie compte.** Un mémo en 5 sections coûte 2,8 fois plus qu'une réponse d'une ligne, pour la même précision. [anthropic-cost-doc — C]
7. **Le multi-agent n'est pas un levier d'économie.** Il consomme environ 15 fois plus de tokens qu'un chat. Un coordinateur avec des workers moins chers réduit le coût de 47 à 55 %, mais perd 10 à 12 points. Les modèles récents délèguent trop volontiers. [anthropic-2025-multiagent, anthropic-cost-doc, anthropic-prompting-doc — C]
8. **Traitement par lots : −50 %** chez Anthropic et OpenAI, pour les tâches qui peuvent attendre. [anthropic-pricing — C]

## Ordre d'application

Chaque levier doit être validé isolément contre une évaluation. Anthropic recommande environ 50 cas et au moins 5 essais par configuration avant une bascule en production.

1. Architecture pensée pour le cache.
2. Audit anti-surcharge des prompts, skills et `AGENTS.md` : retirer MUST et CRITICAL, préambules imposés, contradictions ([A5](a5-adaptation-modeles.md)).
3. Réglage de l'effort par type de tâche, avec escalade sur échec vérifiable.
4. Outillage MCP : chargement à la demande, exécution de code pour les grosses API.
5. Couche de décision légère pour les micro-décisions ([A5](a5-adaptation-modeles.md)).

## Pour le POC

- **Instrumentation :** journaliser l'usage par requête (entrée non cachée, lecture et écriture de cache, sortie dont le raisonnement), puis agréger par tâche.
- **Mesures :** coût par tâche réussie et p90, taux de cache, tokens fixes des serveurs MCP réellement branchés.
- **Questions ouvertes :**
  - Les gains mesurés par les éditeurs se reproduisent-ils dans des outils tiers et sur nos tâches ?
  - Faut-il privilégier l'abonnement ou l'API pour une agence ? C'est aussi une question de confidentialité ([A9](a9-securite.md)).
