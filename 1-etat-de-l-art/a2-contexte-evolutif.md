# A2 — Contexte évolutif

> **QR2** — Comment transformer un flux d'informations hétérogènes, parfois contradictoires, en connaissance fiable, datée et traçable ?
>
> Revue : 2026-09-24 · Collecte : [a2a — contexte et mémoire](collecte/2026-09-23/a2a-contexte-memoire.md), [a2b — contradictions et sources](collecte/2026-09-23/a2b-contradictions-sources.md), [vérification du 2026-09-24](collecte/2026-09-24/verif-a2-contexte-evolutif.md)

## Constats

### Le contexte se dégrade, même à 1 M tokens

1. **La dégradation avec la longueur est robuste.** Elle touche presque tous les modèles testés et persiste même quand l'information utile est parfaitement retrouvée : de 13,9 à 85 points de précision perdus à 30 K tokens au plus, surtout pour des modèles ouverts de 7–8 B ; moins, et pas partout, pour GPT-4o, Claude et Gemini. Elle est pire sur texte cohérent et distracteurs proches, c'est-à-dire exactement le cas d'une base de code ou d'une documentation projet. En 2026, après 800 K tokens, Opus 4.6, GPT-5.4 et Gemini 3.1 ratent 2 à 30 fois plus souvent une action dangereuse dans une transcription d'agent. [liu-2024-lost, hsieh-2024-ruler, modarressi-2025-nolima, chroma-2025-contextrot, du-2025-length, martin-2026-classifierrot — A/B]
2. **Les progrès 2026 sont réels mais pas monotones.** Sur MRCR v2 (8 aiguilles, 512 K à 1 M tokens), le meilleur score publié par un éditeur est passé de 74–78 % (Opus 4.6, GPT-5.5, 2026-02 à 04) à 96 % (GPT-6 Astra, 2026-09-03). Mais Opus 4.7 retombe à 32 % contre 78 % pour Opus 4.6 : un modèle plus récent n'est pas forcément meilleur en contexte long. Anthropic ne publie plus ce test depuis Opus 4.8 (2026-05). Anthropic se contredit aussi sur la nécessité de compacter : son blog marketing (2026-03-13) contre sa propre documentation. [anthropic-2026-1m, anthropic-2026-opus47-card, openai-2026-gpt55, openai-2026-astra, anthropic-2026-opus48-card, anthropic-2026-opus55-card, anthropic-compaction-doc — C, chiffres éditeurs]
3. **En session longue, l'adhérence aux instructions baisse avec l'avancement.** Chaque fonction générée réduit d'environ 5,6 % la cote (odds) de conformité ; l'effet n'est pas linéaire et a été repéré après coup. La taille du fichier d'instructions, entre 25 et 500 lignes, n'a pas d'effet détectable ; la doc Claude Code affirme l'inverse, sans mesure. [mcmillan-2026-adherence — B, auteur unique ; claudecode-memory — C]

### Context engineering : convergence des pratiques, preuves minces

4. **Les acteurs convergent** : fichiers comme mémoire externe, chargement à la demande, compaction, sous-agents, chargement progressif des outils et skills, préfixe stable pour le cache. Les gains annoncés viennent surtout d'évaluations internes d'Anthropic (+39 % en recherche agentique, −84 % de tokens sur 100 tours). [anthropic-2025-context, anthropic-2025-contextmgmt, manus-2025-context, langchain-2025-context — C]
5. **Les mesures indépendantes favorisent le simple.** Masquer les anciennes sorties d'outils donne le même taux de succès qu'un résumé par LLM, pour un coût un peu inférieur ; les deux divisent le coût par plus de deux face à un contexte laissé croître. Réécrire tout le contexte à chaque étape finit par l'effondrer (« context collapse ») ; des mises à jour incrémentales font mieux : +10,6 % sur agents, +8,6 % en finance. [lindenbauer-2025-complexity, zhang-2026-ace — A]
6. **Les fichiers d'instructions n'améliorent pas le succès par défaut ; leur mode de production décide.** Sans évaluation, aucun effet significatif sur le succès : générés par LLM, −0,5 à −2 points pour +20 à +23 % de coût ; écrits par les développeurs, +2,4 points (7 de mieux que les générés) pour jusqu'à +19 % de coût. Les descriptions générales du dépôt n'aident pas. Un guide affiné par des sondes synthétiques porte en revanche la résolution de 25,5 à 33,0 % (un seul modèle ouvert). [gloaguen-2026-agentsmd, shepard-2026-probe — B]

### Mémoire : saturation des benchmarks, faiblesse sur les mises à jour

7. **Les scores des systèmes de mémoire ne sont plus comparables.** Les benchmarks LoCoMo et LongMemEval dépassent 90 % en auto-déclaration (mem0, 2026-04), avec des protocoles divergents et des litiges publics entre éditeurs. Une baseline à base de simples fichiers atteint 74 % sur LoCoMo. [letta-2025-filesystem, zep-2025-mem0, mem0-2026-algo — C]
8. **Le point faible commun est la mise à jour des faits.** Selon le système, 5 à 62 % seulement des mises à jour attendues sont faites correctement ; l'échec dominant est l'omission, pas l'erreur. Chiffres publiés par l'éditeur classé premier (MemOS). [chen-2025-halumem — B]
9. **Tendance 2026 pour les agents de code : une mémoire explicite, inspectable et chargée à la demande.** Les formes varient : fichiers Markdown locaux non versionnés avec un index plafonné (auto memory de Claude Code), fichiers versionnés par git (Letta Context Repositories), notes Markdown liées (Basic Memory), base versionnée Dolt (Beads). [claudecode-memory, letta-2026-contextrepos, basic-memory, beads — C/D]

### Contradictions : le contexte gagne, donc le filtrage doit précéder

10. **Les modèles suivent le contexte.** Face à un contenu erroné, ils abandonnent une connaissance juste plus de 60 % du temps, d'autant plus que l'erreur est plausible. Faire justifier ou répéter le contexte accentue cette dépendance. Le risque principal n'est donc pas la mémoire du modèle mais ce qu'on injecte : un fait périmé ou peu autoritaire sera repris. [wu-2024-clasheval, sun-2026-taskmatters — A]
11. **Les modèles gèrent mal les conflits entre documents**, surtout implicites : aucun modèle testé, GPT-5 compris, n'atteint 50 % sur les conflits qui demandent une inférence. Plusieurs versions datées d'un même fait induisent aussi en erreur. Trois leviers sont mesurés : faire identifier le type de conflit (+5,5 à +9 points), extraire des faits datés (sujet, relation, objet, date) — 81–83 % contre 72–78 % en RAG sur les questions que le modèle rate seul —, faire débattre des agents (+11 à +19 points). [hou-2024-wikicontradict, contextconflict-2026, cattan-2025-conflicts, temporal-qa-2025, wang-2025-madam — A/B]
12. **Un détecteur bon marché d'abord.** Des vérificateurs légers d'une affirmation contre un document atteignent le niveau de GPT-4 pour un coût environ 400 fois plus faible (2024). Un LLM utilisé comme détecteur reste irrégulier, et le raisonnement pas à pas aide certains modèles et en dégrade d'autres. [tang-2024-minicheck, gokul-2025-validators — A/B]
13. **Temps et autorité sont deux axes distincts.** La bi-temporalité (vrai dans le monde / enregistré dans le système) est mûre dans les bases de données et transposée à la mémoire d'agents par Graphiti, qui invalide les faits sans les supprimer et permet de filtrer par date. La règle « le plus récent gagne » ne vaut qu'à autorité égale : un message récent ne doit pas invalider un contrat. Les modèles suivent une hiérarchie implicite des sources (institutions avant personnes et réseaux sociaux), mais la simple répétition d'une source peu crédible la renverse : l'autorité doit être appliquée hors du modèle. [fowler-2021-bitemporal, graphiti, cattan-2025-conflicts, schuster-2026-whosefacts — B/C/D]
14. **Il n'existe aucun benchmark de contradictions sur des documents de projet évolutifs** (specs, comptes rendus, emails), ni en français (recherche du 2026-09-24). Les jeux existants portent sur Wikipédia, le web, l'actualité ou le QA spécialisé ; le plus proche génère des documents juridiques synthétiques. [hou-2024-wikicontradict, cattan-2025-conflicts, contextconflict-2026, temporal-qa-2025, mantravadi-2025-legalwiz — A/B]

### Sources hétérogènes et réunions

15. **L'OCR n'est plus le goulot sur les PDF propres.** De petits modèles spécialisés (1,2 B paramètres au plus) mènent OmniDocBench, devant Gemini 3 Pro et GPT-5.2 (2026-09). Les points durs sont ailleurs : conserver les ancres (page, bloc, passage) jusqu'au fait extrait, lire les formats Office et les emails (Claude n'accepte pas .docx ni .xlsx en bloc document), et les tableurs. [omnidocbench-2026, claude-pdf-doc, docling — B/C]
16. **La chaîne réunion → transcription → résumé cumule les erreurs.** Whisper inventait des phrases entières dans environ 1 % des transcriptions (2023). Les résumés attribuent mal les propos et présentent ce qui a été dit comme un fait. Une décision issue d'une réunion est une affirmation attribuée, à confirmer. [koenecke-2024-whisper, kirstein-2025-meeting, dialsummer-2026 — A/B]
17. **Les notes de réunion sont désormais interrogeables par les agents** via MCP (Granola, Notion) : c'est pratique, mais cela court-circuite toute validation si l'on n'y prend pas garde. [granola-mcp, notion-meeting-notes, notion-mcp-tools — C]

## Approches

| Besoin | Approche | Appui |
|---|---|---|
| Garder le contexte petit | Chargement à la demande, masquage des anciennes sorties, sous-agents d'exploration | [lindenbauer-2025-complexity, anthropic-2025-context] |
| Mémoire de projet | Fichiers versionnés (git), mises à jour incrémentales, index plafonné | [zhang-2026-ace, letta-2026-contextrepos, claudecode-memory] |
| Faits qui changent | Assertion bi-temporelle ; invalidation sans suppression | [graphiti, fowler-2021-bitemporal] |
| Conflits | Typologie + politique par type ; détecteur léger → LLM juge → arbitrage humain | [cattan-2025-conflicts, tang-2024-minicheck] |
| Arbitrage | Décision datée et remplaçable (ADR), qui devient la source la plus autoritaire sur le point tranché | [nygard-2011-adr] |
| Dépendances | Invalidation en cascade de ce qui dépend d'un fait remplacé (truth maintenance) | [doyle-1979-tms] ; aucun outil observé ne le fait |
| Provenance | Trace de la source jusqu'à l'exigence (pre-RS traceability) ; citations au passage | [gotel-1994-traceability, claude-citations-doc] |
| Retrieval | Recherche agentique pour le code ; RAG hybride pour la doc ; graphe pour le raisonnement multi-sauts, graphe temporel pour les faits datés | [li-2024-selfroute, xiang-2026-graphragbench, graphiti] |

## Tensions

- **Recherche agentique contre index sémantique.** Pour le code, Anthropic juge la recherche agentique (grep) préférable, sans publier de données (2026-02). Cursor mesure +12,5 % de bonnes réponses sur son banc interne en y ajoutant une recherche sémantique ; l'effet sur le code conservé n'apparaît que sur les gros dépôts. Les deux sont des éditeurs. [cherny-2026-agentic-search, cursor-2025-semsearch — C/D]
- **Compacter ou repartir à neuf.** Pour les tâches sur plusieurs fenêtres, Anthropic suggère, dans certains cas, de repartir d'une fenêtre neuve et de retrouver l'état depuis les fichiers plutôt que de compacter. OpenAI a entraîné ses modèles à la compaction (2025-11), puis ajoute avec GPT-6 Astra des notes conservées d'une fenêtre à l'autre et une recherche dans les fenêtres passées, car chaque compaction perd des détails (2026-09-03, expérimental). [anthropic-prompting-doc, openai-2025-codexmax, openai-2026-astra — C]
- **Graphe ou fichiers.** Les graphes temporels gèrent mieux les faits datés ; les fichiers sont lisibles, versionnés et portables. Aucune comparaison contrôlée n'existe sur de la mémoire de projet.

## Pour le POC

- **Unité de connaissance : l'assertion.** Énoncé, source et ancre, auteur ou locuteur, autorité, date de validité, statut (proposée, validée, contestée, remplacée). Git fournit gratuitement la date d'enregistrement.
- **Hiérarchie des sources déclarée par projet**, jamais codée en dur : chaque client valide à sa façon.
- **Registre des questions ouvertes** alimenté par la détection de conflits ; arbitrage humain → décision (ADR).
- **Réunions** : transcription horodatée conservée ; décisions stockées comme affirmations attribuées de faible autorité jusqu'à confirmation.
- **Contribution possible au papier :** un jeu de test de contradictions sur documents de projet, en français, avec vérité terrain. Le scénario de référence du POC peut en être la première version.
- **Questions ouvertes :** quelle date retenir pour un fait (envoi, document, date citée) ? Faut-il un seul type d'assertion, ou distinguer faits, exigences et décisions ? Quelle charge d'arbitrage est acceptable pour l'équipe ?
