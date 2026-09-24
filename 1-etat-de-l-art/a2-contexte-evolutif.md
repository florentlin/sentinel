# A2 — Contexte évolutif

> **QR2** — Comment transformer un flux d'informations hétérogènes, parfois contradictoires, en connaissance fiable, datée et traçable ?
>
> Revue : 2026-09-24 · Collecte : [a2a — contexte et mémoire](collecte/2026-09-23/a2a-contexte-memoire.md), [a2b — contradictions et sources](collecte/2026-09-23/a2b-contradictions-sources.md), [vérification du 2026-09-24](collecte/2026-09-24/verif-a2-contexte-evolutif.md)

## Constats

### Le contexte se dégrade, même à 1 M tokens

1. **La dégradation avec la longueur est robuste.** Même quand l'information est parfaitement retrouvée, presque tous les modèles testés perdent en précision : 13,9 à 85 points jusqu'à 30 K tokens, surtout les petits modèles ouverts. La perte est pire sur texte cohérent et distracteurs proches, comme du code ou de la documentation. En 2026, après 800 K tokens, trois modèles frontière ratent 2 à 30 fois plus d'actions dangereuses d'un agent. [liu-2024-lost, hsieh-2024-ruler, modarressi-2025-nolima, chroma-2025-contextrot, du-2025-length, martin-2026-classifierrot — A/B]
2. **Les progrès 2026 sont réels mais pas monotones.** Sur MRCR v2 à 1 M tokens, le meilleur score publié passe de 78 % (Opus 4.6, 2026-02) à 96 % (GPT-6 Astra, 2026-09-03), mais Opus 4.7 retombe à 32 %. Anthropic ne publie plus ce test depuis 2026-05. Son blog marketing (2026-03-13) contredit sa documentation sur la compaction. [anthropic-2026-1m, anthropic-2026-opus47-card, openai-2026-gpt55, openai-2026-astra, anthropic-2026-opus48-card, anthropic-2026-opus55-card, anthropic-compaction-doc — C, chiffres éditeurs]
3. **En session longue, l'adhérence aux instructions baisse.** Chaque fonction générée réduit la cote (odds) de conformité d'environ 5,6 %, effet non linéaire, repéré après coup. Entre 25 et 500 lignes, la taille du fichier d'instructions n'a pas d'effet détectable. La doc Claude Code affirme l'inverse, sans mesure. [mcmillan-2026-adherence — B, auteur unique ; claudecode-memory — C]

### Context engineering : convergence des pratiques, preuves minces

4. **Les acteurs convergent** : fichiers comme mémoire externe, chargement à la demande (contexte, outils, skills), compaction, sous-agents, préfixe stable pour le cache. Les gains annoncés viennent surtout d'évaluations internes d'Anthropic (+39 %, −84 % de tokens). [anthropic-2025-context, anthropic-2025-contextmgmt, manus-2025-context, langchain-2025-context — C]
5. **Les mesures indépendantes favorisent le simple.** Masquer les anciennes sorties d'outils réussit aussi bien qu'un résumé par LLM, pour un peu moins cher. Les deux divisent par plus de deux le coût d'un contexte laissé croître. Réécrire tout le contexte à chaque étape finit par l'effondrer. Des mises à jour incrémentales font mieux, de +8,6 à +10,6 %. [lindenbauer-2025-complexity, zhang-2026-ace — A]
6. **Par défaut, les fichiers d'instructions n'aident pas ; leur mode de production décide.** Aucun effet significatif sur le succès : générés par LLM, −0,5 à −2 points pour +20 à +23 % de coût ; écrits par les développeurs, +2,4 points (+7 face aux générés) pour jusqu'à +19 %. Les descriptions générales du dépôt n'aident pas. Un guide affiné par sondes synthétiques porte la résolution de 25,5 à 33 % (un seul modèle ouvert). [gloaguen-2026-agentsmd, shepard-2026-probe — B]

### Mémoire : saturation des benchmarks, faiblesse sur les mises à jour

7. **Les scores des systèmes de mémoire ne sont plus comparables.** Sur LoCoMo et LongMemEval, mem0 déclare plus de 90 % (2026-04), avec des protocoles divergents et publiquement contestés. De simples fichiers atteignent 74 % sur LoCoMo. [letta-2025-filesystem, zep-2025-mem0, mem0-2026-algo — C]
8. **Le point faible commun est la mise à jour des faits.** Selon le système, 5 à 62 % des mises à jour attendues sont faites correctement. L'échec dominant est l'omission. Chiffres de l'éditeur classé premier (MemOS). [chen-2025-halumem — B]
9. **Tendance 2026 des agents de code : une mémoire explicite, inspectable, chargée à la demande.** Les formes varient : Markdown local non versionné (auto memory de Claude Code), fichiers versionnés par git (Letta), notes Markdown liées (Basic Memory), base Dolt versionnée (Beads). [claudecode-memory, letta-2026-contextrepos, basic-memory, beads — C/D]

### Contradictions : le contexte gagne, donc le filtrage doit précéder

10. **Les modèles suivent le contexte.** Face à un contenu erroné, ils abandonnent une connaissance juste plus de 60 % du temps. Faire justifier ou répéter le contexte accentue cette dépendance. Le risque principal est donc ce qu'on injecte : un fait périmé ou peu autoritaire sera repris. [wu-2024-clasheval, sun-2026-taskmatters — A]
11. **Les modèles gèrent mal les conflits entre documents**, surtout implicites : aucun modèle testé n'y atteint 50 %. Plusieurs versions datées d'un même fait les trompent aussi. Leviers mesurés : identifier le type de conflit (+5,5 à +9 points), extraire des faits datés (81–83 % contre 72–78 % en RAG, sur les questions ratées sans contexte), faire débattre des agents (+11 à +19 points). [hou-2024-wikicontradict, contextconflict-2026, cattan-2025-conflicts, temporal-qa-2025, wang-2025-madam — A/B]
12. **Un détecteur bon marché d'abord.** Des vérificateurs légers d'une affirmation contre un document égalent GPT-4 pour 400 fois moins cher (2024). Un LLM juge reste irrégulier : le raisonnement pas à pas aide certains modèles et en dégrade d'autres. [tang-2024-minicheck, gokul-2025-validators — A/B]
13. **Temps et autorité sont deux axes distincts.** La bi-temporalité (date de validité / date d'enregistrement), mûre en bases de données, est transposée à la mémoire d'agents par Graphiti, qui invalide les faits sans les supprimer. La règle « le plus récent gagne » ne vaut qu'à autorité égale : un message récent n'invalide pas un contrat. Les modèles hiérarchisent les sources, mais répéter une source peu crédible renverse cet ordre : l'autorité doit être appliquée hors du modèle. [fowler-2021-bitemporal, graphiti, cattan-2025-conflicts, schuster-2026-whosefacts — B/C/D]
14. **Il n'existe aucun benchmark de contradictions sur des documents de projet évolutifs**, ni en français (recherche du 2026-09-24). Le plus proche génère des documents juridiques synthétiques. [hou-2024-wikicontradict, cattan-2025-conflicts, contextconflict-2026, temporal-qa-2025, mantravadi-2025-legalwiz — A/B]

### Sources hétérogènes et réunions

15. **L'OCR n'est plus le goulot sur les PDF propres.** De petits modèles spécialisés mènent OmniDocBench (2026-09). Les points durs sont ailleurs : conserver les ancres jusqu'au fait extrait, lire les formats Office, les emails et les tableurs. Claude refuse .docx et .xlsx en bloc document. [omnidocbench-2026, claude-pdf-doc, docling — B/C]
16. **La chaîne réunion → transcription → résumé cumule les erreurs.** Whisper inventait des phrases entières dans environ 1 % des transcriptions (2023). Les résumés attribuent mal les propos et les présentent comme des faits. [koenecke-2024-whisper, kirstein-2025-meeting, dialsummer-2026 — A/B]
17. **Les notes de réunion sont désormais interrogeables par les agents** via MCP (Granola, Notion), ce qui peut court-circuiter toute validation. [granola-mcp, notion-meeting-notes, notion-mcp-tools — C]

## Approches

| Besoin | Approche | Appui |
|---|---|---|
| Garder le contexte petit | Chargement à la demande, masquage des anciennes sorties, sous-agents d'exploration | [lindenbauer-2025-complexity, anthropic-2025-context] |
| Mémoire de projet | Fichiers versionnés (git), mises à jour incrémentales, index plafonné | [zhang-2026-ace, letta-2026-contextrepos, claudecode-memory] |
| Faits qui changent | Assertion bi-temporelle ; invalidation sans suppression | [graphiti, fowler-2021-bitemporal] |
| Conflits | Typologie + politique par type ; détecteur léger → LLM juge → arbitrage humain | [cattan-2025-conflicts, tang-2024-minicheck] |
| Arbitrage | Décision datée et remplaçable (ADR), source la plus autoritaire sur le point tranché | [nygard-2011-adr] |
| Dépendances | Invalidation en cascade de ce qui dépend d'un fait remplacé (truth maintenance) | [doyle-1979-tms] ; aucun outil observé ne le fait |
| Provenance | Trace de la source jusqu'à l'exigence (pre-RS traceability) ; citations au passage | [gotel-1994-traceability, claude-citations-doc] |
| Retrieval | Recherche agentique pour le code ; RAG hybride pour la doc ; graphe pour le raisonnement multi-sauts, graphe temporel pour les faits datés | [li-2024-selfroute, xiang-2026-graphragbench, graphiti] |

## Tensions

- **Recherche agentique contre index sémantique.** Pour le code, Anthropic préfère la recherche agentique (grep), sans données publiées (2026-02). Cursor y ajoute une recherche sémantique : +12,5 % de bonnes réponses sur son banc interne. L'effet sur le code conservé n'apparaît que sur les gros dépôts. Les deux sont des éditeurs. [cherny-2026-agentic-search, cursor-2025-semsearch — C/D]
- **Compacter ou repartir à neuf.** Pour les tâches sur plusieurs fenêtres, Anthropic suggère, dans certains cas, de repartir à neuf en relisant l'état dans les fichiers. OpenAI a entraîné ses modèles à compacter (2025-11), puis ajoute avec GPT-6 Astra des notes persistantes, car chaque compaction perd des détails (2026-09-03, expérimental). [anthropic-prompting-doc, openai-2025-codexmax, openai-2026-astra — C]
- **Graphe ou fichiers.** Les graphes temporels gèrent mieux les faits datés ; les fichiers sont lisibles, versionnés et portables. Aucune comparaison contrôlée n'existe sur de la mémoire de projet.

## Pour le POC

- **Unité de connaissance : l'assertion.** Énoncé, source et ancre, auteur ou locuteur, autorité, date de validité, statut (proposée, validée, contestée, remplacée). Git fournit gratuitement la date d'enregistrement.
- **Hiérarchie des sources déclarée par projet**, jamais codée en dur : chaque client valide à sa façon.
- **Registre des questions ouvertes** alimenté par la détection de conflits ; arbitrage humain → décision (ADR).
- **Réunions** : transcription horodatée conservée ; décisions stockées comme affirmations attribuées de faible autorité jusqu'à confirmation.
- **Contribution possible au papier :** un jeu de test de contradictions sur documents de projet, en français, avec vérité terrain. Le scénario de référence du POC peut en être la première version.
- **Questions ouvertes :** quelle date retenir pour un fait (envoi, document, date citée) ? Faut-il un seul type d'assertion, ou distinguer faits, exigences et décisions ? Quelle charge d'arbitrage est acceptable pour l'équipe ?
