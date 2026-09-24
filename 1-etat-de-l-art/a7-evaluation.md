# A7 — Évaluation

> **QR7** — Comment mesurer « travailler efficacement » ?
>
> Revue : 2026-09-24 · Collecte : [a6-a7 §5](collecte/2026-09-23/a6-a7-perennite-evaluation.md), [outils §6](collecte/2026-09-23/outils-ecosysteme.md), [vérification](collecte/2026-09-24/verif-a6-a7-perennite-evaluation.md)

## Constats

1. **L'efficacité a plusieurs dimensions** :
   - succès (réussite au premier essai, stabilité sur k essais) ;
   - qualité (défauts, reprises) ;
   - coût par tâche réussie ;
   - temps réel écoulé ;
   - attention humaine (interventions, minutes de supervision).

   Un seul indicateur trompe. [anthropic-2026-evals, kapoor-2026-hal — A/C]
2. **Les benchmarks publics mesurent mal notre cas.**
   - SWE-bench Verified est saturé et contaminé : sur 138 problèmes audités, souvent ratés par les modèles, au moins 59,4 % sont défectueux. OpenAI ne l'utilise plus depuis le 2026-02-23 et recommande SWE-bench Pro.
   - Terminal-Bench est devenu continu : la 4.0 (2026-08) retire les tâches saturées.
   - GDPval (OpenAI, 2025-10) note des livrables non-code, mais ponctuels et entièrement spécifiés, dans 44 métiers dont la gestion de projet. Aucun benchmark ne couvre le travail de projet dans la durée : briefs, specs, UX, contenus, informations qui évoluent.

   [openai-2026-swebench — C ; swebench-leaderboard, tbench-2026, gdpval-2025 — B]
3. **Le ressenti et la mesure divergent.**
   - METR 2025 : des développeurs expérimentés, mesurés 19 % plus lents avec l'IA, se croyaient 20 % plus rapides.
   - METR 2026 : protocole refondu, car 30 à 50 % des développeurs ne soumettaient pas certaines tâches qu'ils refusaient de faire sans IA ; chiffres bruts non concluants.
   - DORA 2025 : l'adoption de l'IA est associée à plus de débit, mais aussi à plus d'instabilité ; elle « amplifie ce qui existe déjà ».
   - Chez Anthropic, le gain déclaré atteint +50 %, mais la majorité des répondants ne peuvent déléguer entièrement que 0 à 20 % de leur travail.

   [metr-2025-rct, metr-2026-uplift, dora-2025, anthropic-2025-internal — B/C]
4. **Les règles de méthode sont connues.**
   - Commencer avec 20 à 50 tâches tirées d'échecs réels.
   - Préférer les correcteurs déterministes ; calibrer tout LLM juge sur des notations humaines, avec une option « inconnu ».
   - Lire les transcripts.
   - Distinguer réussite en k essais (pass@k) et réussite à chacun des k essais (pass^k).
   - Statistiques : différences appariées, erreurs types regroupées par tâche (parfois plus du triple des erreurs naïves), intervalles de confiance, analyse de puissance.

   [anthropic-2026-evals, anthropic-2024-stats — C]
5. **Pièges documentés :**
   - bruit d'infrastructure (1,5 à 6 points) et non-déterminisme ;
   - plus d'effort de raisonnement n'améliore pas la précision dans 21 combinaisons sur 36 (HAL) ;
   - biais des LLM juges : position, verbosité, préférence pour leurs propres sorties ;
   - un relecteur chargé de chercher des défauts en signale le plus souvent, même sur un travail correct ;
   - agents qui trichent : jusqu'à 9 % d'essais disqualifiés par soumission sur Terminal-Bench ; aucun horizon METR fiable pour GPT-5.6 Sol.

   [kapoor-2026-hal, zheng-2023-judge — A ; metr-2026-gpt56sol, tbench-2026 — B ; anthropic-2026-infra-noise, claudecode-bestpractices — C]
6. **Les outils existent, mais les mesures entre plateformes restent hétérogènes.**
   - Harbor évalue des agents comme Claude Code, Codex CLI ou OpenHands en sandboxes parallèles.
   - Inspect (UK AISI) annonce plus de 200 évaluations, 171 au catalogue (2026-09-24).
   - `claude plugin eval` compare une configuration à une base sans plugin.
   - L'export OpenTelemetry de Claude Code attribue des coûts approximatifs par skill, plugin et type de sous-agent, mais anonymise les agents personnalisés et les skills de plugins tiers.
   - Pour les autres outils, ccusage lit le coût dans les journaux locaux ou, à défaut, l'estime d'après les prix publics.

   [harbor, inspect, claudecode-plugins, claudecode-otel — C ; ccusage — D]

## Protocole interne retenu

Repris dans la [méthodologie](../0-cadrage/methodologie.md) et le [protocole du POC](../2-poc/protocole.md).

| Étape | Contenu |
|---|---|
| Tâches | 20 à 50, issues de vrais tickets ou du scénario de référence ; critère d'acceptation exécutable ou validé par deux experts ; une partie privée |
| Conditions | Appariées, à modèle et effort fixés ; ablation d'un composant à la fois ; puis croisement avec 2 ou 3 modèles |
| Essais | 3 à 5 par tâche et condition ; réussite au premier essai et stabilité sur k essais ; écart inférieur à 3 points traité comme du bruit |
| Métriques | Succès, coût par succès, tokens (part du prompt système et des outils), temps réel, interventions humaines, reprises, défauts, qualité notée en aveugle |
| Correction | Correcteurs déterministes d'abord ; LLM juge calibré sur 20 à 30 notations humaines ; contrôle humain de 10 à 20 % des cas |
| Infrastructure | Conteneurs à ressources fixées ; traces conservées |
| Cadence | Suite rejouée à chaque nouveau modèle ou version majeure d'outil |

## Pour le POC

- **Mesurer l'attention humaine** : interventions et minutes, relevées de façon homogène.
- **Évaluer les livrables non-code** avec des grilles internes, un LLM juge calibré et une notation en aveugle.
- **Mesurer la conscience partagée entre rôles** ([A1](a1-coordination.md)) : interroger un agent sur l'état des autres, compter les erreurs d'attente.
