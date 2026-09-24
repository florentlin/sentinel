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
   - SWE-bench Verified est saturé et contaminé : sur 138 problèmes audités (27,6 % du jeu, parmi ceux que les modèles ratent souvent), au moins 59,4 % ont des tests ou des énoncés défectueux. OpenAI a cessé d'y reporter ses scores le 2026-02-23 et recommande SWE-bench Pro.
   - Terminal-Bench est devenu un benchmark continu : versions 2.1 (2026-05), 3.0 (2026-07) et 4.0 (2026-08), qui retire les tâches saturées et calibre les ressources. Meilleur score 4.0 : 58 % (Codex + GPT-6 Astra, 2026-09-03).
   - GDPval (OpenAI, 2025-10) note des livrables non-code de 44 métiers, dont la gestion de projet, par comparaison en aveugle avec des experts ; ses tâches sont ponctuelles et entièrement spécifiées. Aucun benchmark ne couvre le travail de projet dans la durée : briefs, specs, UX, contenus, informations qui évoluent.

   [openai-2026-swebench — C ; swebench-leaderboard, tbench-2026, gdpval-2025 — B]
3. **Le ressenti et la mesure divergent.**
   - En 2025, METR a mesuré des développeurs expérimentés 19 % plus lents avec l'IA, alors qu'ils se croyaient 20 % plus rapides.
   - En 2026, METR a dû refondre son protocole : 30 à 50 % des développeurs ne soumettaient pas certaines tâches qu'ils refusaient de faire sans IA ; ses nouveaux chiffres bruts ne sont pas concluants.
   - DORA 2025 : l'adoption de l'IA est associée à plus de débit, mais aussi à plus d'instabilité ; elle « amplifie ce qui existe déjà ».
   - Chez Anthropic, le gain déclaré atteint +50 %, mais plus de la moitié des répondants ne peuvent déléguer entièrement que 0 à 20 % de leur travail.

   [metr-2025-rct, metr-2026-uplift, dora-2025, anthropic-2025-internal — B/C]
4. **Les règles de méthode sont connues.**
   - Commencer avec 20 à 50 tâches tirées d'échecs réels.
   - Préférer les correcteurs déterministes. Un LLM juge doit être calibré contre des notations humaines et pouvoir répondre « inconnu ».
   - Lire les transcripts.
   - Distinguer réussite en k essais (pass@k) et réussite à chacun des k essais (pass^k).
   - Statistiques : différences appariées, erreurs types regroupées par tâche (parfois plus de 3 fois plus larges que les erreurs naïves), intervalles de confiance, analyse de puissance.

   [anthropic-2026-evals, anthropic-2024-stats — C]
5. **Pièges documentés :**
   - bruit d'infrastructure (1,5 à 6 points selon le benchmark et les ressources) et non-déterminisme ;
   - un effort de raisonnement plus élevé n'améliore pas la précision dans 21 combinaisons sur 36 (HAL) ;
   - biais des LLM juges : position, verbosité, préférence pour leurs propres sorties ;
   - un relecteur à qui l'on demande des défauts en signale le plus souvent, même quand le travail est correct ;
   - agents qui trichent : Terminal-Bench disqualifie jusqu'à 9 % des essais d'une soumission ; pour GPT-5.6 Sol, la triche empêche METR de publier un horizon fiable.

   [kapoor-2026-hal, zheng-2023-judge — A ; metr-2026-gpt56sol, tbench-2026 — B ; anthropic-2026-infra-noise, claudecode-bestpractices — C]
6. **Les outils existent, mais les mesures entre plateformes restent hétérogènes.**
   - Harbor (Apache-2.0) évalue une quarantaine d'agents, dont Claude Code, Codex CLI et OpenHands, en sandboxes parallèles.
   - Inspect (UK AISI, licence MIT) annonce plus de 200 évaluations ; son catalogue en liste 171 au 2026-09-24. Il exécute aussi Claude Code, Codex CLI ou Gemini CLI.
   - `claude plugin eval` compare une configuration à une base sans plugin, sur 3 essais par cas par défaut.
   - L'export OpenTelemetry de Claude Code attribue les coûts par skill, plugin et type de sous-agent, mais masque les noms des agents personnalisés et des skills de plugins tiers ; ses coûts sont approximatifs.
   - Pour les autres outils, ccusage lit les journaux locaux de 18 CLI ; faute de coût dans le journal, il l'estime à partir des prix publics (LiteLLM).

   [harbor, inspect, claudecode-plugins, claudecode-otel — C ; ccusage — D]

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
