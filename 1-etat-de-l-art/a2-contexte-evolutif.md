# A2 — Contexte évolutif

> **QR2** — Comment transformer un flux d'informations hétérogènes, parfois contradictoires, en connaissance fiable, datée et traçable ?
>
> Revue : 2026-09-23 · Collecte : [a2a — contexte et mémoire](collecte/2026-09-23/a2a-contexte-memoire.md), [a2b — contradictions et sources](collecte/2026-09-23/a2b-contradictions-sources.md)

## Constats

### Le contexte se dégrade, même à 1 M tokens

1. **La dégradation avec la longueur est robuste.** Elle touche tous les modèles testés et persiste même quand l'information utile est parfaitement retrouvée : de −14 % à −85 %. Elle est pire sur texte cohérent et distracteurs proches, c'est-à-dire exactement le cas d'une base de code ou d'une documentation projet. [liu-2024-lost, hsieh-2024-ruler, modarressi-2025-nolima, chroma-2025-contextrot, du-2025-length — A/B]
2. **Les progrès 2026 sont réels mais pas monotones.** Sur MRCR à 1 M tokens, les meilleurs modèles atteignent 74–78 %, mais Opus 4.7 retombe à 32 % contre 78 % pour Opus 4.6. Un modèle plus récent n'est pas forcément meilleur en contexte long. Anthropic se contredit sur la nécessité de compacter : son blog marketing contre sa propre documentation. [anthropic-2026-opus46, anthropic-2026-1m, anthropic-compaction-doc — C/D]
3. **En session longue, l'adhérence aux instructions baisse avec l'avancement.** Chaque fonction générée réduit les chances de conformité d'environ 6 %. La taille du fichier d'instructions, entre 25 et 500 lignes, n'a pas d'effet détectable. [mcmillan-2026-adherence — B, auteur unique]

### Context engineering : convergence des pratiques, preuves minces

4. **Les acteurs convergent** : fichiers comme mémoire externe, chargement à la demande, compaction, sous-agents, chargement progressif des outils et skills, préfixe stable pour le cache. Les gains annoncés viennent surtout d'évaluations internes (+39 %, −84 % de tokens). [anthropic-2025-context, anthropic-2025-contextmgmt, manus-2025-context, langchain-2025-context — C]
5. **Les mesures indépendantes favorisent le simple.** Masquer les anciennes sorties d'outils donne le même taux de succès qu'un résumé par LLM, pour moitié moins cher. Réécrire tout le contexte à chaque étape finit par l'effondrer (« context collapse ») ; des mises à jour incrémentales font mieux, de +8 à +11 %. [lindenbauer-2025-complexity, zhang-2026-ace — A]
6. **Les fichiers d'instructions n'aident que s'ils sont écrits par des humains et ciblés.** Générés par LLM : −3 % de succès et +20 % de coût. Écrits par les développeurs : +4 %. Les descriptions générales du dépôt n'aident pas. [gloaguen-2026-agentsmd — B]

### Mémoire : saturation des benchmarks, faiblesse sur les mises à jour

7. **Les scores des systèmes de mémoire ne sont plus comparables.** Les benchmarks LoCoMo et LongMemEval dépassent 90 % en auto-déclaration, avec des protocoles divergents et des litiges publics entre éditeurs. Une baseline à base de simples fichiers atteint 74 % sur LoCoMo. [letta-2025-filesystem, zep-2025-mem0, mem0-2026-algo — C/D]
8. **Le point faible commun est la mise à jour des faits.** Selon le système, 5 à 62 % seulement des mises à jour sont correctes (chiffres publiés par l'éditeur classé premier). [chen-2025-halumem — B]
9. **Tendance 2026 pour les agents de code : des fichiers versionnés, lisibles par l'humain et chargés progressivement.** C'est le choix de l'auto memory de Claude Code, de Letta (Context Repositories), de Basic Memory et de Beads. [claudecode-memory, letta-2026-contextrepos, basic-memory, beads — C/D]

### Contradictions : le contexte gagne, donc le filtrage doit précéder

10. **Les modèles suivent le contexte.** Ils adoptent un contenu erroné plus de 60 % du temps. Le risque principal n'est donc pas la mémoire du modèle mais ce qu'on injecte : un fait périmé ou peu autoritaire sera repris. [wu-2024-clasheval — A]
11. **Les modèles gèrent mal les conflits entre documents**, surtout implicites et temporels, y compris GPT-5. Trois leviers sont mesurés : demander un raisonnement explicite sur le type de conflit (+ net), extraire des faits datés (sujet, relation, objet, date) — 81–83 % contre 78 % en RAG —, faire débattre des agents (+11 à +19 points). [hou-2024-wikicontradict, cattan-2025-conflicts, contextconflict-2026, temporal-qa-2025, wang-2025-madam — A/B]
12. **Un détecteur bon marché d'abord.** Des vérificateurs de faits légers atteignent le niveau de GPT-4 pour un coût environ 400 fois plus faible. Un LLM utilisé comme détecteur reste irrégulier, et le raisonnement pas à pas aide certains modèles et en dégrade d'autres. [tang-2024-minicheck, gokul-2025-validators — A/B]
13. **Temps et autorité sont deux axes distincts.** La bi-temporalité (vrai dans le monde / enregistré dans le système) est mûre dans les bases de données et transposée à la mémoire d'agents par Graphiti, qui invalide les faits sans les supprimer. La règle « le plus récent gagne » ne vaut qu'à autorité égale : un message récent ne doit pas invalider un contrat. [fowler-2021-bitemporal, graphiti, cattan-2025-conflicts — A/C]
14. **Il n'existe aucun benchmark de contradictions sur des documents de projet évolutifs** (specs, comptes rendus, emails), ni en français. [a2b, lacunes]

### Sources hétérogènes et réunions

15. **L'OCR n'est plus le goulot sur les PDF propres.** Les petits modèles spécialisés mènent les benchmarks. Les points durs sont ailleurs : conserver les ancres (page, bloc, passage) jusqu'au fait extrait, lire les formats Office et les emails (Claude n'accepte pas .docx ni .xlsx en entrée directe), et les tableurs. [omnidocbench-2026, claude-pdf-doc, docling — B/C]
16. **La chaîne réunion → transcription → résumé cumule les erreurs.** La transcription invente des phrases dans environ 1 % des cas. Les résumés attribuent mal les propos et présentent ce qui a été dit comme un fait. Une décision issue d'une réunion est une affirmation attribuée, à confirmer. [koenecke-2024-whisper, kirstein-2025-meeting, dialsummer-2026 — A/B]
17. **Les notes de réunion sont désormais interrogeables par les agents** via MCP (Granola, Notion) : c'est pratique, mais cela court-circuite toute validation si l'on n'y prend pas garde. [granola-mcp, notion-meeting-notes — C]

## Approches

| Besoin | Approche | Appui |
|---|---|---|
| Garder le contexte petit | Chargement à la demande, masquage des anciennes sorties, sous-agents d'exploration | [lindenbauer-2025-complexity, anthropic-2025-context] |
| Mémoire de projet | Fichiers versionnés (git), mises à jour incrémentales, index plafonné | [zhang-2026-ace, claudecode-memory] |
| Faits qui changent | Assertion bi-temporelle ; invalidation sans suppression | [graphiti, fowler-2021-bitemporal] |
| Conflits | Typologie + politique par type ; détecteur léger → LLM juge → arbitrage humain | [cattan-2025-conflicts, tang-2024-minicheck] |
| Arbitrage | Décision datée et remplaçable (ADR), qui devient la source la plus autoritaire sur le point tranché | [nygard-2011-adr] |
| Dépendances | Invalidation en cascade de ce qui dépend d'un fait remplacé (truth maintenance) | [doyle-1979-tms] ; aucun outil ne le fait |
| Provenance | Trace de la source jusqu'à l'exigence (pre-RS traceability) ; citations au passage | [gotel-1994-traceability, claude-citations-doc] |
| Retrieval | Recherche agentique pour le code ; RAG hybride pour la doc ; graphe temporel pour les faits datés | [li-2024-selfroute, xiang-2026-graphragbench] |

## Tensions

- **Recherche agentique contre index sémantique.** Pour le code, Anthropic juge la recherche agentique (grep) suffisante ; Cursor mesure +12,5 % en y ajoutant une recherche sémantique sur les gros dépôts. Les deux sont des éditeurs. [cherny-2026-agentic-search, cursor-2025-semsearch — C]
- **Compacter ou repartir à neuf.** Anthropic recommande désormais de repartir d'une fenêtre neuve et de retrouver l'état depuis les fichiers plutôt que de compacter. OpenAI entraîne ses modèles à la compaction. [anthropic-prompting-doc, openai-2025-codexmax — C]
- **Graphe ou fichiers.** Les graphes temporels gèrent mieux les faits datés ; les fichiers sont lisibles, versionnés et portables. Aucune comparaison contrôlée n'existe sur de la mémoire de projet.

## Pour le POC

- **Unité de connaissance : l'assertion.** Énoncé, source et ancre, auteur ou locuteur, autorité, date de validité, statut (proposée, validée, contestée, remplacée). Git fournit gratuitement la date d'enregistrement.
- **Hiérarchie des sources déclarée par projet**, jamais codée en dur : chaque client valide à sa façon.
- **Registre des questions ouvertes** alimenté par la détection de conflits ; arbitrage humain → décision (ADR).
- **Réunions** : transcription horodatée conservée ; décisions stockées comme affirmations attribuées de faible autorité jusqu'à confirmation.
- **Contribution possible au papier :** un jeu de test de contradictions sur documents de projet, en français, avec vérité terrain. Le scénario de référence du POC peut en être la première version.
- **Questions ouvertes :** quelle date retenir pour un fait (envoi, document, date citée) ? Faut-il un seul type d'assertion, ou distinguer faits, exigences et décisions ? Quelle charge d'arbitrage est acceptable pour l'équipe ?
