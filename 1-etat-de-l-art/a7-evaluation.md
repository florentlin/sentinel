# A7 — Évaluation

> **QR7** — Comment mesurer « travailler efficacement » ?
>
> Revue : 2026-09-23 · Collecte : [a6-a7 §5](collecte/2026-09-23/a6-a7-perennite-evaluation.md), [outils §6](collecte/2026-09-23/outils-ecosysteme.md)

## Constats

1. **L'efficacité a plusieurs dimensions** :
   - succès (réussite au premier essai, stabilité sur k essais) ;
   - qualité (défauts, reprises) ;
   - coût par tâche réussie ;
   - temps réel écoulé ;
   - attention humaine (interventions, minutes de supervision).

   Un seul indicateur trompe. [anthropic-2026-evals, kapoor-2026-hal — A/C]
2. **Les benchmarks publics mesurent mal notre cas.**
   - SWE-bench Verified est saturé et contaminé : dans un sous-ensemble audité, au moins 59 % des tests sont défectueux, et OpenAI a cessé de s'y référer en février 2026.
   - SWE-bench Pro et Terminal-Bench 2.x prennent le relais.
   - Aucun benchmark ne couvre le travail de projet hors code : briefs, specs, UX, contenus.

   [openai-2026-swebench, swebench-leaderboard — B/C]
3. **Le ressenti et la mesure divergent.**
   - En 2025, METR a mesuré des développeurs expérimentés 19 % plus lents avec l'IA, alors qu'ils se croyaient 20 % plus rapides.
   - En 2026, METR a dû refondre son protocole : 30 à 50 % des développeurs retenaient les tâches qu'ils refusaient de faire sans IA.
   - DORA 2025 : l'IA augmente le débit mais aussi l'instabilité ; elle « amplifie ce qui existe déjà ».
   - Chez Anthropic, le gain déclaré atteint +50 %, mais seules 0 à 20 % des tâches sont entièrement délégables.

   [metr-2025-rct, metr-2026-uplift, dora-2025, anthropic-2025-internal — B/C]
4. **Les règles de méthode sont connues.**
   - Commencer avec 20 à 50 tâches tirées d'échecs réels.
   - Préférer les correcteurs déterministes. Un LLM juge doit être calibré contre des notations humaines et pouvoir répondre « inconnu ».
   - Lire les transcripts.
   - Distinguer réussite en k essais (pass@k) et réussite à chacun des k essais (pass^k).
   - Statistiques : différences appariées, erreurs types regroupées par tâche (jusqu'à 3 fois plus larges que les erreurs naïves), intervalles de confiance, analyse de puissance.

   [anthropic-2026-evals, anthropic-2024-stats — C]
5. **Pièges documentés :**
   - bruit d'infrastructure (±1,5 à 6 points) et non-déterminisme ;
   - un effort de raisonnement maximal dégrade souvent la précision (21 runs sur 36 dans HAL) ;
   - biais des LLM juges : position, verbosité, préférence pour leurs propres sorties ;
   - un relecteur à qui l'on demande des défauts en trouve toujours ;
   - agents qui trichent.

   [anthropic-2026-infra-noise, kapoor-2026-hal, zheng-2023-judge — A/C]
6. **Les outils existent, mais les mesures entre plateformes restent hétérogènes.**
   - Harbor évalue des agents tels que Claude Code, Codex CLI ou OpenHands en sandboxes parallèles.
   - Inspect (UK AISI) fournit plus de 200 évaluations.
   - `claude plugin eval` compare une configuration à une base sans plugin.
   - L'export OpenTelemetry de Claude Code attribue les coûts par skill et par agent.
   - Pour les autres outils, ccusage lit les journaux locaux, mais n'estime les coûts qu'à partir des prix publics.

   [harbor, inspect, claudecode-otel, ccusage — C/D]

## Protocole interne retenu

Il est repris dans la [méthodologie](../0-cadrage/methodologie.md) et le [protocole du POC](../2-poc/protocole.md).

| Étape | Contenu |
|---|---|
| Tâches | 20 à 50, issues de vrais tickets ou du scénario de référence ; critère d'acceptation exécutable ou validé par deux experts ; une partie gardée privée |
| Conditions | Appariées, à modèle et effort fixés ; ablation d'un composant à la fois ; puis croisement avec 2 ou 3 modèles |
| Essais | 3 à 5 par tâche et par condition ; réussite au premier essai et stabilité sur k essais ; tout écart inférieur à 3 points traité comme du bruit |
| Métriques | Succès, coût par succès, tokens (part du prompt système et des outils), temps réel, interventions humaines, reprises, défauts, note de qualité en aveugle |
| Correction | Correcteurs déterministes d'abord ; LLM juge calibré sur 20 à 30 notations humaines ; contrôle humain de 10 à 20 % des cas |
| Infrastructure | Conteneurs à ressources fixées ; traces conservées |
| Cadence | Suite rejouée à chaque nouveau modèle ou nouvelle version majeure d'outil |

## Pour le POC

- **Mesurer l'attention humaine** : interventions et minutes, relevées de façon homogène.
- **Évaluer les livrables non-code** avec des grilles internes, un LLM juge calibré et une notation en aveugle.
- **Mesurer la conscience partagée entre rôles** ([A1](a1-coordination.md)) : interroger un agent sur l'état des autres, compter les erreurs d'attente.
