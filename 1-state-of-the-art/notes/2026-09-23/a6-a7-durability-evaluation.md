# A6–A7 — Pérennité des harnesses face aux progrès des modèles & évaluation du « travail efficace » avec des agents IA

*Collecte du 2026-09-23. Accès restreint pendant la collecte : le proxy bloquait arxiv.org, metr.org, openai.com, martinfowler.com, cognition.ai, vercel.com, langchain.com, ycombinator.com, entre autres. Le budget de recherche web s'est épuisé en cours de route. Lu intégralement : anthropic.com, docs Claude (platform.claude.com, code.claude.com), blog Google Cloud, dépôts GitHub publics clonés (openai-cookbook, METR/eval-analysis-public, SWE-bench leaderboards, Harbor, HAL, mini-SWE-agent, Agentless, MAST, blog de L. Martin, promptfoo, Langfuse, Inspect) et issues GitHub. Le reste vient d'extraits de recherche ou de sources secondaires : à re-vérifier avant toute citation dans le papier.*

*Marqueurs. **(lu)** : source primaire lue en session. **(extrait)** : connu seulement par un extrait de recherche ou un agrégateur. **(non vérifié)** : connaissance antérieure non re-vérifiée. Types de source : [peer-reviewed] [preprint] [benchmark] [doc officielle] [blog fournisseur] [communauté] [calcul interne]. **[chiffre fournisseur]** : chiffre publié par un vendeur, non audité.*

---

## 1. La valeur d'un harness dépend-elle de la capacité du modèle ? Arguments et données

### Takeaway
La valeur d'un harness ne croît pas avec la capacité du modèle. Deux familles de composants évoluent en sens inverse :
- **Les composants qui compensent une faiblesse de comportement se déprécient à chaque génération**, jusqu'à devenir nuisibles. Exemples : décomposition imposée, resets de contexte, relectures ou vérifications obligatoires, consignes du type « be thorough », orchestration multi-agents.
- **Les composants qui fournissent un environnement et un signal de vérification gardent leur valeur.** Exemples : outils génériques, tests, sandbox, feedback.

Ordres de grandeur mesurés :
- Sur SWE-bench Verified, un agent *bash-only* d'environ 100 lignes se place à 2–4 pp du meilleur scaffold, à modèle égal.
- Sur Terminal-Bench 2.x, les écarts attribués au harness vont de 4,5 à 13,7 pp.
- Le seul bruit d'infrastructure pèse déjà 1,5 à 6 pp.

### Cited Findings

**Arguments fondateurs**
- **Sutton, « The Bitter Lesson » (13/03/2019).** « The biggest lesson that can be read from 70 years of AI research is that general methods that leverage computation are ultimately the most effective, and by a large margin. » [essai] (citation lue via L. Martin ; date non vérifiée) — [Sutton](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)
- **Hyung Won Chung (OpenAI), conférence.** « Add structures needed for the given level of compute and data available. Remove them later, because these shortcuts will bottleneck further improvement. » Cité par Lance Martin (LangChain), qui ajoute qu'on « échoue souvent à retirer » toute la structure ajoutée. [communauté] (lu, source secondaire) — [L. Martin, « Learning the Bitter Lesson », 30/07/2025](https://rlancemartin.github.io/2025/07/30/bitter_lesson/) ; [vidéo Chung](https://youtu.be/orDKvo8h71o)
- **Retour d'expérience de L. Martin sur open-deep-research.**
  - Fin 2024 : workflow orchestrator-worker sans tool calling, jugé plus fiable à l'époque.
  - Ce choix est devenu un goulot quand le tool calling et MCP se sont améliorés.
  - Le passage en multi-agents a été incomplet : les sections restaient écrites en parallèle, d'où des rapports décousus.
  - Après retrait de cette structure : 43,5 sur Deep Research Bench (top 10).
  - Leçons tirées : « Understand your application structure / Re-evaluate structure as models improve / Make it easy to remove structure ».
  - [blog praticien] (lu) — [même source](https://rlancemartin.github.io/2025/07/30/bitter_lesson/)
- **L. Martin, « Agent design patterns » (09/01/2026).** « Much of the prompting or scaffolding packed into agent harnesses might get absorbed by models. » [blog praticien] (lu) — [source GitHub du billet](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md)

**Position d'Anthropic (qui évolue dans le temps)**
- **« Building effective agents » (E. Schluntz, B. Zhang, 19/12/2024).** « consider adding complexity *only* when it demonstrably improves outcomes ». Les frameworks « often create extra layers of abstraction that can obscure the underlying prompts and responses ». Sur SWE-bench : « we actually spent more time optimizing our tools than the overall prompt ». [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **« Raising the bar on SWE-bench Verified » (06/01/2025).** « give as much control as possible to the language model itself, and keep the scaffolding minimal ». Deux outils seulement (bash, edit) donnent 49 % (état de l'art précédent : 45 %). Le billet note aussi que la performance « can vary significantly based on this scaffolding, even when using the same underlying AI model ». [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet)
- **« Effective context engineering » (29/09/2025).** « "Do the simplest thing that works" will likely remain our best advice ». Et : « As model capabilities improve, agentic design will trend towards letting intelligent models act intelligently, with progressively less human curation. » [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **« Effective harnesses for long-running agents » (J. Young, 26/11/2025).**
  - Architecture : un agent initializer, puis des coding agents. Artefacts d'état : feature list en JSON (200+ features marquées « failing »), `claude-progress.txt`, `init.sh`, commits git.
  - Échecs traités : tentative de one-shot qui épuise le contexte, déclaration de victoire prématurée, features cochées sans test end-to-end.
  - **Aucun résultat chiffré.**
  - Le billet reconnaît : « still unclear whether a single, general-purpose coding agent performs best … or … a multi-agent architecture ».
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- **« Harness design for long-running application development » (P. Rajasekaran, 24/03/2026).**
  - Harness à trois rôles : planner, generator, evaluator (ce dernier via Playwright MCP).
  - Avec Opus 4.5, « Retro Game Maker » : solo en 20 min pour 9 $, harness complet en 6 h pour 200 $, soit 20× le coût [chiffre fournisseur]. Pas de métrique de qualité chiffrée dans ce qui a été lu.
  - Passage à Opus 4.6 : « I started by removing the sprint construct entirely ». L'evaluator ne passe plus qu'une fois, en fin de run. Opus 4.6 ayant « largely removed » la *context anxiety*, les context resets sont supprimés. App DAW : 3 h 50 pour 124,70 $.
  - Principe énoncé : « Every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing, both because they may be incorrect, and because they can quickly go stale as models improve. »
  - Méthode : les coupes radicales ont échoué à reproduire la performance. L'auteur est passé à « removing one component at a time and reviewing what impact it had ».
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps)

**Position d'OpenAI et de l'équipe Codex**
- **« Harness engineering: leveraging Codex in an agent-first world » (R. Lopopolo, 11/02/2026).** Expérience interne de 5 mois : environ 1 M de lignes, 0 ligne écrite à la main. Les humains conçoivent l'environnement. Face à un échec : « what capability is missing, and how do we make it both legible and enforceable for the agent? » [blog fournisseur] (extrait, openai.com bloqué) — [OpenAI](https://openai.com/index/harness-engineering/) ; [fiche wiki](https://businessdatasolutions.github.io/ai-wiki/sources/2026-02-11-lopopolo-codex-harness-engineering)
- **Codex Prompting Guide (cookbook, cible `gpt-5.3-codex`).**
  - Partir du prompt standard Codex-Max et « make tactical additions ».
  - Pour un prompt optimisé pour GPT-5 ou un modèle tiers, « we recommend making more significant changes ».
  - « remove all prompting for the model to communicate an upfront plan, preambles, or other status updates during the rollout, as this can cause the model to stop abruptly ».
  - La compaction native remplace « ad-hoc scaffolding and conversation summarization ».
  - [doc officielle] (lu) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/codex_prompting_guide.ipynb)
- **GPT-5 Prompting Guide (août 2025), cas Cursor.**
  - Le bloc « `<maximize_context_understanding>` Be THOROUGH… » fonctionnait avec les modèles plus anciens. Avec GPT-5, il est devenu « counterproductive » : « caused the model to overuse tools by calling search repetitively ». Correction : langage adouci.
  - Sur les consignes contradictoires : « poorly-constructed prompts containing contradictory or vague instructions can be more damaging to GPT-5 than to other models, as it expends reasoning tokens searching for a way to reconcile the contradictions ».
  - [doc officielle] (lu) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/gpt-5_prompting_guide.ipynb)
- **GPT-5.2 Prompting Guide.** Le modèle a une « More deliberate scaffolding: Builds clearer plans and intermediate structure by default ». Il fait donc lui-même une partie de ce que faisaient les scaffolds de planification. [doc officielle] (lu) — [openai-cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/gpt-5-2_prompting_guide.ipynb)

**Équipe Claude Code**
- **Boris Cherny.**
  - Une copie de « The Bitter Lesson » est affichée dans l'équipe. Mot d'ordre : « never bet against the model », et construire pour le modèle attendu dans 6 mois.
  - Lors de YC Startup School 2026 (fin juillet 2026, juste après la sortie d'Opus 5), il aurait dit avoir supprimé **plus de 80 % du system prompt de Claude Code** : le modèle serait « a little bit more intelligent without these prompts ».
  - Consigne attribuée : « Every 6 months, delete your claude.md file, delete your skills, and delete your hooks ».
  - [communauté, reprises secondaires] (extrait ; vidéo YC non accessible) — [YC Library](https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code) ; [BigGo](https://finance.biggo.com/news/7df48019614f68c0) ; [barath.ai](https://www.barath.ai/learnings/boris-cherny-yc-startup-school-2026) ; [reporails](https://reporails.com/articles/opus-5-delete-your-claudemd)
- **Taille des jeux d'outils.** Claude Code utilise « around a dozen tools » et Manus « fewer than 20 tools » (propos de B. Cherny et P. Ji rapportés par L. Martin, 2026). [communauté] (lu, source secondaire) — [L. Martin 2026](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md)

**Agents minimalistes face aux agents complexes (mesures)**
- **mini-SWE-agent.** « Just some 100 lines of python ». Bash seul, sans interface de tool calling. Actions indépendantes via `subprocess.run`, historique linéaire. « Scores >74% on SWE-bench verified ». Constat de l'équipe : « as LMs have become more capable, a lot of this is not needed at all ». [README] (lu) — [GitHub](https://github.com/SWE-agent/mini-swe-agent)
- **Comparaison, à modèle égal, sur les données officielles du leaderboard SWE-bench Verified** (`leaderboards.json`, commit du 2026-09-01) :

  | Modèle | mini-SWE-agent | Meilleur scaffold complexe | Écart |
  |---|---|---|---|
  | Claude Opus 4.5 | 76,8 % (high, 0,75 $/instance, 2026-02-17) | 79,2 % (Sonar Foundation Agent ; live-SWE-agent) | 2,4 pp |
  | Gemini 3 Pro | 74,2 % | 77,4 % (live-SWE-agent) | 3,2 pp |
  | Claude Sonnet 4.5 | 71,4 % | 74,8 % (Sonar) | 3,4 pp |

  - Autres runs mini-SWE-agent : Opus 4.6 à 75,6 % (0,55 $) ; MiniMax M2.5 à 75,8 % pour **0,07 $**/instance.
  - Beaucoup de soumissions complexes portent `checked=False` : elles ne sont pas vérifiées par l'équipe SWE-bench.
  - [benchmark + calcul interne] (lu) — [SWE-bench leaderboards.json](https://github.com/SWE-bench/swe-bench.github.io/blob/master/data/leaderboards.json)
- **Agentless (UIUC, 2024).** Pipeline sans agent : localisation, réparation, validation. 27,3 % sur SWE-bench Lite à 0,34 $/issue (juillet 2024), puis 40,7 % sur Lite et 50,8 % sur Verified avec Claude 3.5 Sonnet (décembre 2024). [preprint + README] (lu) — [GitHub](https://github.com/OpenAutoCoder/Agentless) ; [arXiv 2407.01489](https://arxiv.org/abs/2407.01489)
- **Terminus-2**, agent de référence de Harbor et Terminal-Bench. Le modèle reçoit la sortie du terminal et répond en JSON `{analysis, plan, commands[{keystrokes, duration}]}`. Les keystrokes sont envoyés tels quels, façon tmux, sans aucun outil spécialisé. [code source] (lu) — [Harbor, `terminus-json-plain.txt`](https://github.com/harbor-framework/harbor)
- **Scaffolds utilisés par METR.** Les mesures METR de la frontière reposent sur des scaffolds génériques : `metr_agents/react` pour les modèles Anthropic et Google, `triframe` pour OpenAI. Ce ne sont pas les CLI des vendeurs. [données] (lu) — [METR/eval-analysis-public, TH1.1 `runs.jsonl`](https://github.com/METR/eval-analysis-public)

**HAL, ablations et effet du scaffold**
- **HAL, Holistic Agent Leaderboard (Kapoor et al., Princeton ; arXiv 2510.11977 ; ICLR 2026).**
  - Échelle : 21 730 rollouts, 9 modèles × 9 benchmarks (code, web, science, service client), environ 40 k$.
  - Une reasoning effort plus élevée a **réduit** la précision dans 21 runs sur 36.
  - Sur ScienceAgentBench, o4-mini et GPT-5 font tous deux 30 %, mais o4-mini coûte environ 5× moins.
  - Les modèles les plus chers sont rarement les plus cost-effective.
  - Affirmation relevée seulement dans des résumés secondaires : un modèle intermédiaire avec un meilleur scaffold peut battre un modèle frontier mal outillé.
  - [peer-reviewed, ICLR 2026] (extrait, arXiv bloqué) — [arXiv](https://arxiv.org/abs/2510.11977) ; [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0928f924a344aaebbb7f6cd8d56e34c-Paper-Conference.pdf)
- **Statut actuel de HAL.** Le harness est archivé : « HAL leaderboard results are no longer being updated through this harness. We are focusing our current work on agent reliability » (Reliability Dashboard). [README] (lu, commit 2026-07-01) — [princeton-pli/hal-harness](https://github.com/princeton-pli/hal-harness)
- **LangChain, deepagents-cli.** Sur Terminal-Bench 2.0, le score passe de 52,8 à 66,5 (+13,7 pts, du top 30 au top 5) « by only changing the harness ». Moyens : boucles d'auto-vérification, détection de boucles, injection de contexte (carte des répertoires, alertes de budget de temps), « reasoning sandwich ». Modèle et date non vérifiés. [blog fournisseur] (extrait) — [LangChain](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)
- **Terminal-Bench 2.1, notion de « model–harness fit ».** Claude Opus 4.6 obtient 79,8 % avec ForgeCode contre 75,3 % avec Capy. Citation attribuée à V. Trivedy (LangChain) : « Opus 4.6 in Claude Code scores far below Opus 4.6 in other harnesses ». [communauté] (extrait) — [N. Bustamante](https://nicolasbustamante.com/blog/model-harness-fit) ; [Snorkel TB 2.1](https://snorkel.ai/leaderboard/terminal-bench-2-1/)
- **Anthropic, bruit d'infrastructure (G. Segato, 05/02/2026).**
  - Sur Terminal-Bench 2.0, l'écart entre ressources les plus strictes et ressources illimitées atteint **+6 pp (p < 0,01)**. Sur SWE-bench, +1,54 pp à 5× la RAM.
  - Recommandation : « leaderboard differences below 3 percentage points deserve skepticism until the eval configuration is documented and matched ».
  - « A few-point lead might signal a real capability gap—or it might just be a bigger VM. »
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/infrastructure-noise)
- **Google Research, « Towards a Science of Scaling Agent Systems » (déc. 2025).**
  - 180 configurations : 5 architectures × 3 familles de LLM.
  - La coordination multi-agents a un rendement **décroissant ou négatif** (β = −0,408, p < 0,001) dès que le mono-agent dépasse environ 45 %.
  - Les agents indépendants amplifient les erreurs 17,2×, contre 4,4× en coordination centralisée. R² prédictif = 0,513.
  - [preprint] (extrait) — [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) ; [Google Research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)
- **POSTECH, « The Interplay of Harness Design and Post-Training in LLM Agents » (24/06/2026).** Le harness est traité comme une dimension contrôlée : outils exposés, descriptions, informations auxiliaires. « Performance improves monotonically with harness informativeness at zero-shot », et cela se maintient après post-training in-distribution. Harness et post-training « cannot be treated as separable ». [preprint] (extrait, abstract seulement) — [arXiv 2606.25447](https://arxiv.org/abs/2606.25447)
- **Optimisation automatique de harness (2026).** Self-Harness annonce +20 pp sur Terminal-Bench 2.0 pour des modèles ouverts (MiniMax, Qwen, GLM). Meta-Harness (Stanford IRIS) optimise le harness de bout en bout. [preprints] (extrait via une liste communautaire, affirmations non vérifiées) — [Self-Harness 2606.09498](https://arxiv.org/abs/2606.09498) ; [Meta-Harness 2603.28052](https://arxiv.org/abs/2603.28052) ; [awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering)

**Contradictions à signaler**
- **Le harness compte-t-il beaucoup ou peu ?**
  - Beaucoup, selon HAL, LangChain et Bustamante : de 4,5 à 13,7 pp.
  - Peu, selon SWE-bench Verified : 2–4 pp entre mini-SWE-agent et le meilleur scaffold.
  - Et une partie de ces écarts tient au bruit d'infrastructure (1,5 à 6 pp).
  - Pistes de réconciliation :
    - le type de benchmark (Terminal-Bench est long, riche en environnement ; SWE-bench Verified est saturé) ;
    - la nature des gains (vérification et contexte d'environnement plutôt que consignes de comportement) ;
    - l'adéquation harness–modèle.
- **Anthropic prône la simplicité (2024–2025)** mais publie en 2026 un harness à 3 agents qui coûte 20× plus. Le même billet justifie la complexité à la frontière de ce que le modèle ne sait pas faire, puis la retire dès le modèle suivant.
- **POSTECH (« plus informatif = mieux ») face à « less is more ».** Distinction probable : un harness *informatif* (outils, observations, feedback) n'est pas un harness *prescriptif* (règles de comportement).

### Inferences
- Distinguer deux catégories :
  - le **harness-environnement** (outils génériques, sandbox, tests, état persistant, feedback), qui garde sa valeur ;
  - le **harness-béquille** (consignes de comportement, orchestration forcée, vérifications prescrites), dont la valeur décroît à chaque génération et peut devenir négative.
- **Les gains de harness semblent plus grands pour les modèles faibles ou bon marché** : Self-Harness sur modèles ouverts, seuil de 45 % chez Google. Un harness pourrait donc surtout servir à rendre viables des modèles moins chers. Sur un modèle frontier, le gain marginal est faible.
- **Le harness du vendeur n'est pas forcément le meilleur pour son propre modèle** (Trivedy). METR mesure d'ailleurs la frontière avec des scaffolds génériques simples. Il faut donc évaluer model × harness, jamais le modèle seul.
- **Tout écart inférieur à environ 3 pp entre harnesses est non concluant** sans configuration d'infrastructure appariée.

### Gaps
- **Aucune étude contrôlée publique** ne compare les harnesses communautaires lourds (OmO, BMAD, SuperClaude, spec-kit) à un CLI nu sur les mêmes tâches avec des modèles de 2026.
- **Harness engineering d'OpenAI** : détails non lus (openai.com bloqué) — taille de l'AGENTS.md « table des matières », nombre de PR, taille de l'équipe.
- **Chiffres de HAL par scaffold** : non lus (arXiv bloqué).
- **Déclarations de Noam Brown** et **interviews de l'équipe Codex** sur le retrait du scaffolding à chaque génération : non trouvées ou non vérifiées. Pour Codex, seule la guidance des prompting guides est documentée.
- **Primaire du « −80 % » de Claude Code** (vidéo YC) : non consulté.

---

## 2. Retours de terrain : harnesses devenus contre-productifs, et guidance des fournisseurs

### Takeaway
Les signaux de terrain convergent, y compris pour le cas GPT-5.6 Sol + OmO de l'utilisateur, vers un mécanisme identifiable :
- Des règles d'orchestration et de vérification pensées pour des modèles moins autonomes, souvent **contradictoires**, poussent les modèles récents à **sur-planifier, sur-déléguer et sur-vérifier**.
- Ces modèles sont plus littéraux, plus proactifs et plus consciencieux. Résultat : temps et tokens multipliés.
- Anthropic et OpenAI recommandent désormais **explicitement** de retirer ces instructions.

Limite : l'essentiel est **anecdotique** (n = 1–2 tâches, sans contrôle). Aucune comparaison contrôlée « harness lourd contre CLI nu » n'a été trouvée.

### Cited Findings

**Cas oh-my-opencode / oh-my-openagent (OmO)**
- **Statut.**
  - Projet renommé oh-my-openagent ; le paquet npm reste publié sous les deux noms.
  - En janvier 2026, Anthropic a bloqué l'OAuth des abonnements Claude dans les outils tiers, en citant OmO ; ses CGU ont été formalisées en février 2026 [communauté/presse] (extrait) — [npm](https://www.npmjs.com/package/oh-my-openagent) ; [opencode #6930](https://github.com/anomalyco/opencode/issues/6930).
  - Au 23/09/2026, OmO route déjà vers GPT-6 Astra, Sol et Luna, et vers Claude Opus 5.5 [communauté] (lu) — [#8701](https://github.com/code-yeongyu/oh-my-openagent/issues/8701), [#8714](https://github.com/code-yeongyu/oh-my-openagent/issues/8714).
- **#6074, « GPT-5.6 overuses orchestration tools » (13/07/2026).**
  - GPT-5.6 est routé vers la famille de prompts écrite pour GPT-5.5.
  - Le prompt injecte « Multi-step task? ALWAYS consult Plan Agent first. Anything else (2+ steps…) -> task(subagent_type="plan") FIRST », ce qui contredit les exemptions d'exécution directe.
  - Constat : « GPT-5.6 must choose among contradictory rules… when direct action and an additional tool call are both defensible, it tends to choose the latter ».
  - Impacts listés : latence, coût, surfaces d'échec, adhérence réduite aux consignes. Les tests du dépôt ne vérifient que la présence de chaînes de caractères.
  - [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6074)
- **#6087 (13/07/2026).** Hephaestus sur `gpt-5.6-sol` invoque Metis et fait une pré-planification « à la Prometheus ». Ce comportement n'était pas observé avec `gpt-5.5` en v4.13.0. [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6087)
- **#6128, revue « ulw-plan » non convergente (15/07/2026).**
  - Tâche 1 : **34 rounds de revue** (Prometheus → Momus + Oracle), avant implémentation. Les derniers rounds ajoutent des exigences spéculatives. Le blocage n'a cessé qu'en changeant de modèle.
  - Tâche 2 : avec un « contrat de revue » restreint fourni à la main, **3 rounds**.
  - Non observé avec DeepSeek V4 ni GPT-5.5. Des boucles de 18 rounds sont déjà mentionnées dans la PR #5908.
  - [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/6128)
- **#8190 (12/09/2026).**
  - La revue interne à OmO (sisyphus sur un modèle Anthropic haut de gamme en reasoning max) manque un défaut latent.
  - La même revue, confiée en one-shot à un Codex CLI ou un Claude CLI autonome, trouve ce défaut « plus several more » (plus de 100 tool calls).
  - Diagnostic de l'auteur : « Strongest-tier model, worse result => we suspect the gap is the harness/method ».
  - [communauté, n=1] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/8190)
- **#4600 (29/05/2026), mesures d'un utilisateur.** Requête d'environ 181 KB, dont un system prompt d'environ 64 KB renvoyé à chaque requête ; la description du seul outil `skill` fait 38 854 caractères. [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4600)
- **#4091 (16/05/2026), allègement des prompts en production.** Prompt Librarian réduit de 6 184 à ~700 tokens (−89 %), Sisyphus de 4 638 à ~4 000 (−14 %). « No degradation » sur des tâches standard (GLM-5.1, Sonnet 4, Gemini 2.5 Pro). La vérification repose toutefois sur un audit par LLM : protocole faible. [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4091)
- **PR opencode #26821 (fusionnée le 16/05/2026).** Allègement des prompts shell, todowrite et task (todowrite : 1 380 → 337 mots). Justification du mainteneur : « models have gotten much smarter and most of these details should have little to no impact on outcomes at this stage ». [communauté/mainteneur] (lu) — [GitHub](https://github.com/anomalyco/opencode/pull/26821)
- **#4144 (18/05/2026).** Sisyphus sur GPT-5.5 suit des `system-reminder` hallucinés comme s'ils étaient réels ; le comportement se corrige en revenant à une version antérieure d'OpenCode. Illustre le couplage harness × modèle × version d'outil. [communauté] (lu) — [GitHub](https://github.com/code-yeongyu/oh-my-openagent/issues/4144)
- **Revue de G. Glukhov.** Les runs OmO consommeraient « approximately three times the tokens » d'OpenCode nu dans certains scénarios. [communauté] (extrait) — [glukhov.org](https://www.glukhov.org/ai-devtools/opencode/oh-my-opencode-experience/)
- **Contexte GPT-5.6.**
  - Sorti le 09/07/2026 en variantes Luna, Terra et Sol. Pour Sol, S. Altman annonce « 54 % more token-efficient » en coding [marketing] (extrait) — [OpenAI](https://openai.com/index/gpt-5-6/) ; [Wikipedia](https://en.wikipedia.org/wiki/GPT-5.6).
  - Depuis : GPT-6 Astra (03/09/2026), puis GPT-6 Sol et Luna (22/09/2026) (extrait) — [TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/) ; [OpenAI](https://openai.com/index/gpt-6-astra/).
- **Cas de l'utilisateur (interne, n=1).** Avec GPT-5.6 Sol, OmO a mis environ 4 h de raisonnement pour un résultat obtenu en moins d'1 h avec un seul prompt, sans harness. C'est une anecdote, mais cohérente avec les mécanismes documentés en #6074, #6087 et #6128.

**SuperClaude et BMAD**
- **SuperClaude #299 (24/08/2025).** Une session fraîche est déjà à **64k/200k tokens (32 %)** avant toute saisie : MCP tools 37,6k, system tools 12,3k, memory files 10,5k. [communauté] (lu) — [GitHub](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/299)
- **SuperClaude, fichiers de configuration.** Environ 70k tokens rapportés. [communauté] (extrait) — [#64](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/64)
- **BMAD #1235 (01/01/2026).** `create-story` consomme **80–100k tokens par étape** (Sonnet via Claude Code), sur un PRD de ~1 400 lignes et une architecture de ~4 800 lignes. Cause identifiée : « unbounded deep analysis ». [communauté] (lu) — [GitHub](https://github.com/bmad-code-org/BMAD-METHOD/issues/1235)
- **BMAD #1188 (25/12/2025).** Le workflow de validation impose 3 sessions pour une seule tâche logique. Message du modèle cité par l'auteur : « I just burned 100K tokens and accomplished nothing ». [communauté] (lu) — [GitHub](https://github.com/bmad-code-org/BMAD-METHOD/issues/1188)

**Spec-driven development (SDD)**
- **B. Böckeler (Thoughtworks, octobre 2025), sur Kiro, spec-kit et Tessl.**
  - Sur un petit bug fix, Kiro a produit 4 user stories et 16 critères d'acceptation.
  - Constats : surcharge de revue, fausse impression de contrôle, mauvaise adaptation aux petites tâches.
  - Elle distingue trois niveaux : spec-first, spec-anchored, spec-as-source.
  - [blog praticien] (extrait, martinfowler.com bloqué) — [discussion HN](https://news.ycombinator.com/item?id=45610996) ; [résumé](https://daniliants.com/insights/understanding-spec-driven-development-kiro-spec-kit-and-tessl/)
- **F. Zaninotto (Marmelab), « Spec-Driven Development: The Waterfall Strikes Back » (12/11/2025).** Risque d'un retour au big-design-up-front. [blog praticien] (extrait) — [Marmelab](https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html)
- **Nuance côté fournisseur.**
  - Opus 5 « performs best when given the complete task specification up front and left to run » (lu).
  - Claude Code : « Plan mode is useful, but also adds overhead… If you could describe the diff in one sentence, skip the plan » (lu).
  - [doc officielle] — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) ; [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

**Setups multi-agents lourds**
- **Anthropic, système de recherche multi-agents (13/06/2025).**
  - +90,2 % contre Opus 4 en mono-agent, sur une eval de recherche interne [chiffre fournisseur].
  - Un agent consomme environ **4×** les tokens d'un chat ; un système multi-agents environ **15×**. Les tokens expliquent 80 % de la variance sur BrowseComp.
  - Réserve du billet : « most coding tasks involve fewer truly parallelizable tasks than research ».
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **Cognition, « Don't Build Multi-Agents » (W. Yan, 2025).** Partage de contexte insuffisant entre sous-agents. [blog fournisseur] (référencé par L. Martin, non relu) — [Cognition](https://cognition.ai/blog/dont-build-multi-agents)
- **MAST, « Why Do Multi-Agent Systems Fail? » (Berkeley).** Taxonomie des échecs multi-agents et jeu de données de plus de 1 000 traces annotées. [preprint] (README lu) — [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) ; [GitHub](https://github.com/multi-agent-systems-failure-taxonomy/MAST)
- **Guidance Anthropic sur les sous-agents.**
  - Opus 4.6 a « a strong predilection for subagents… where a simpler, direct approach would suffice ».
  - Pour Opus 5, la délégation « multiplies cost and time when applied to small tasks ». Anthropic recommande des caps déterministes : `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, `max_budget_usd`.
  - [doc officielle] (lu) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) ; [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)

**Guidance des fournisseurs : moins de prompting et de scaffolding**
- **Anthropic, recommandations générales.**
  - Opus 4.5 et 4.6 « may now overtrigger. The fix is to dial back any aggressive language » : « CRITICAL: You MUST use this tool when… » devient « Use this tool when… ».
  - « Remove over-prompting… "If in doubt, use [tool]" will cause overtriggering. »
  - « Prefer general instructions over prescriptive steps… Claude's reasoning frequently exceeds what a human would prescribe. »
  - « Where a technique names a specific model, treat it as measured on that model and re-check it against your own evals. »
  - [doc officielle] (lu) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Opus 5.**
  - Sur les consignes de vérification explicites (« use a subagent to verify »…) : « remove them: instructions like these cause over-verification… removing them reduces wasted tokens with no loss in quality [chiffre fournisseur]. The same applies to legacy harness scaffolding that adds separate verification steps. »
  - « If you carried effort defaults over from a prior model, re-run an effort sweep on your own evals. »
  - [doc officielle] (lu) — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)
- **Fable 5 et Mythos 5.**
  - « Capability improvements at this level are also a good prompt to re-evaluate which instructions, tools, and guardrails are still needed. »
  - « Skills developed for prior models are often too prescriptive… and can degrade output quality. »
  - Un compte à rebours de tokens affiché par le harness déclenche chez le modèle des propositions d'arrêt ou de résumé : Anthropic conseille de ne pas l'exposer.
  - [doc officielle] (lu) — [Prompting Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- **Opus 5.5.** Effort par défaut abaissé à `medium`, et davantage de réflexion par tour à effort égal : « Re-run your effort sweep rather than carrying a setting over ». Les contournements de vision côté prompt « may no longer be needed ». [doc officielle] (lu) — [What's new Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5)
- **Vercel, « We removed 80% of our agent's tools » (fin 2025).** L'agent text-to-SQL interne d0 a été réduit à un outil bash sur le système de fichiers. Taux de succès : 100 % contre 80 %. Exemple de requête : 141 s, 19 étapes, 67 483 tokens. [blog fournisseur, eval interne de petite taille] (extrait) — [Vercel](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)

**Anecdote ou mesure : classement des éléments ci-dessus**

| Élément | Nature de la preuve | Contrôle |
|---|---|---|
| Cas utilisateur, OmO #6074, #6087, #6128, #8190 | anecdote (n = 1–2 tâches) | aucun (parfois un changement de modèle comme contre-exemple) |
| OmO #4600, SuperClaude #299, BMAD #1235 | mesure de consommation (tokens, KB) | pas de mesure de résultat |
| Vercel d0, OmO #4091 | avant/après interne | protocole non publié |
| Anthropic multi-agents, allègement du prompt Claude Code | eval interne du fournisseur | non reproductible |
| SWE-bench mini, HAL, Google scaling, bruit d'infrastructure | mesure publique | reproductible, mais sur benchmark |

**Contradictions**
- **Vérification par sous-agents : consignes opposées selon le modèle.**
  - Pour Fable 5 : « Separate, fresh-context verifier subagents tend to outperform self-critique ».
  - Pour Opus 5 : « do not use subagents to verify or double-check your own work ».
  - La guidance est **spécifique au modèle** et donc elle-même périssable.
- **Multi-agents : résultats opposés.** Anthropic mesure +90 % en recherche ; Google trouve un rendement négatif au-delà de 45 %, et Cognition déconseille. Le critère discriminant est la parallélisabilité réelle de la tâche. Anthropic concède lui-même que le code l'est peu.

### Inferences
- **Le cas 4 h / 1 h de l'utilisateur s'explique par un mécanisme documenté** :
  - des règles obligatoires et contradictoires (planification dès 2 étapes, délégation « no exceptions ») ;
  - des boucles de revue sans plafond ;
  - des tendances propres à GPT-5.6 (conservatisme, préférence pour l'outil).
  - Le guide GPT-5 d'OpenAI le prédit : les contradictions consomment des reasoning tokens.
- **« Harness drift ».** Les harnesses communautaires calibrés pour le modèle N−1 se dégradent sur le modèle N. OmO route GPT-5.6 vers les prompts écrits pour GPT-5.5. Les mainteneurs doivent maintenir des familles de prompts par modèle : un coût d'entretien récurrent.
- **Indicateurs d'alerte à instrumenter :**
  - nombre de rounds de planification ou de revue ;
  - nombre de sous-agents lancés par tâche ;
  - part des tokens consommés par le system prompt et les définitions d'outils ;
  - temps jusqu'à la première modification de code ;
  - rapport tokens / diff utile.

### Gaps
- **Pas de comparaison contrôlée OmO, BMAD ou spec-kit contre un CLI nu** (qualité, temps, coût) sur des tâches identiques avec les modèles de 2026.
- **Correctif OmO** (PR #6856) et commentaires des mainteneurs non lus.
- **Résultats qualité de BMAD et SDD** : aucune donnée trouvée ; on n'a que des coûts.
- **Primaire Vercel** non lu : nombre de requêtes évaluées inconnu.

---

## 3. Principes de conception « model-proof » : qui défend quoi, avec quelles preuves

### Takeaway
Les praticiens et les fournisseurs convergent sur quelques principes :
- **Harness mince**, construit sur des primitives génériques : bash, fichiers, git, CLI.
- **Chaque composant = une hypothèse datée** sur une faiblesse du modèle. Il doit être retirable et ablaté un par un à chaque changement de modèle.
- **Séparer la connaissance projet durable des instructions de comportement périssables.** Le durable : ce qui n'est pas dérivable du code, les tests, les conventions. Le périssable : incitations, orchestration, vérification imposée par consigne.
- **Contrôler par la vérification exécutable et des garde-fous déterministes** (tests, hooks, caps, budgets, niveau d'effort) plutôt que par des consignes emphatiques.

Côté preuves, c'est surtout de l'expertise : les seules ablations publiées sont des études de cas de fournisseurs, et aucune étude longitudinale n'existe.

### Cited Findings
- **Principe « hypothèse à stress-tester » et méthode d'ablation (Anthropic, 24/03/2026).** Composants retirés un par un ; les coupes massives ont échoué. [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- **Chung et L. Martin : ajouter puis retirer la structure.**
  - Ce qui rend la structure retirable : « Make it easy to remove structure ». Les abstractions de framework rendent ce retrait coûteux (d'accord avec W. Yan et H. Chase).
  - L. Martin garde LangGraph mais n'en utilise que les briques bas niveau.
  - [blog praticien] (lu) — [L. Martin](https://rlancemartin.github.io/2025/07/30/bitter_lesson/) ; [H. Chase](https://blog.langchain.com/how-to-think-about-agent-frameworks/)
- **Simplicité, transparence, ACI** (agent-computer interface) : « spent more time optimizing our tools than the overall prompt ». [blog fournisseur] (lu) — [Anthropic 2024](https://www.anthropic.com/engineering/building-effective-agents)
- **Context engineering (Anthropic, 29/09/2025).**
  - System prompt à la « right altitude » : ni « brittle logic » codée en dur, ni consigne vague.
  - « minimal viable set of tools ».
  - Récupération just-in-time, notes structurées, compaction.
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Séparer le durable du périssable (docs Claude Code).**
  - CLAUDE.md : « For each line, ask: "Would removing this cause Claude to make mistakes?" If not, cut it. Bloated CLAUDE.md files cause Claude to ignore your actual instructions! »
  - À inclure : commandes non devinables, règles de style qui s'écartent des défauts, tests, étiquette du repo, décisions d'architecture, particularités d'environnement, pièges.
  - À exclure : ce qui est dérivable du code, les conventions standard, la documentation d'API détaillée, l'information qui change souvent, les tutoriels, les descriptions fichier par fichier.
  - « Treat CLAUDE.md like code… prune it regularly, and test changes by observing whether Claude's behavior actually shifts. »
  - Les hooks sont « deterministic », les instructions CLAUDE.md seulement « advisory ». Les skills se chargent à la demande.
  - « Give Claude a check it can run. »
  - [doc officielle] (lu) — [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- **Ré-évaluer par modèle.** « treat it as measured on that model and re-check it against your own evals » ; refaire un sweep d'effort à chaque modèle (Opus 5, Opus 5.5). [doc officielle] (lu) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Garde-fous déterministes plutôt que prose.** Caps de sous-agents par variables d'environnement, `max_budget_usd`, task budgets, paramètre `effort` comme « primary control ». [doc officielle] (lu) — [Prompting Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) ; [Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5)
- **L'état vit dans l'environnement, pas dans le prompt.**
  - Pour les agents longs, Anthropic utilise une feature list en JSON (« less likely to… overwrite JSON files compared to Markdown »), un fichier de progression et git [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents).
  - « Claude's latest models are extremely effective at discovering state from the local filesystem », d'où la suggestion de repartir d'un contexte neuf plutôt que de compacter [doc officielle] (lu) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
- **Hygiène de la mémoire (Fable 5).** « Store one lesson per file… Don't save what the repo or chat history already records… delete notes that turn out to be wrong. » [doc officielle] (lu) — [Prompting Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- **Rendre les capacités « legible and enforceable » (OpenAI).** Environnement conçu pour l'agent, application mécanique des règles. [blog fournisseur] (extrait) — [OpenAI](https://openai.com/index/harness-engineering/)
- **Mécanique AGENTS.md dans Codex.** Fichiers fusionnés de la racine vers le répertoire courant, avec plafond de taille, et injectés comme messages de rôle `user` : c'est le canal de la connaissance projet. [doc officielle] (lu) — [Codex prompting guide](https://github.com/openai/openai-cookbook/blob/main/examples/gpt-5/codex_prompting_guide.ipynb)
- **Peu d'outils, actions poussées vers l'ordinateur.**
  - Manus : quelques outils atomiques (bash), CLI découvertes via `--help`, déchargement du contexte vers le système de fichiers ; le « cache hit rate » y est la métrique n°1.
  - Vercel est passé à un seul outil bash.
  - [communauté/fournisseur] (lu via L. Martin ; Vercel en extrait) — [L. Martin 2026](https://github.com/rlancemartin/rlancemartin.github.io/blob/master/_posts/2026-01-09-agent_design.md) ; [Vercel](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)
- **Harness comme artefact portable et optimisable.**
  - Natural-Language Agent Harnesses : logique de contrôle externalisée en langage naturel, exécutée par un runtime partagé.
  - Meta-Harness et auto-harness : réoptimisation automatique, avec contrôle de non-régression.
  - [preprints/communauté] (extrait via liste communautaire) — [NLAH 2603.25723](https://arxiv.org/abs/2603.25723) ; [Meta-Harness 2603.28052](https://arxiv.org/abs/2603.28052)

**Contradictions**
- **« Harness mince » contre POSTECH** (plus d'information, plus de performance) **et les gains de LangChain.** Réconciliation probable : mince en *prescription*, riche en *information d'environnement et en feedback*. OmO #4091 affirme même que la documentation d'outils est redondante avec les schémas (anecdotique), ce qui contredit en partie POSTECH.
- **« Delete tous les 6 mois »** (Cherny, secondaire) contre l'échec des coupes massives chez Anthropic (2026). La suppression doit être **mesurée**, pas dogmatique.

### Inferences
Grille de durabilité proposée, à tester dans le POC :

| Durabilité | Composants |
|---|---|
| **Durable** | connaissance projet non dérivable (commandes, conventions, décisions d'architecture, pièges client) ; vérification exécutable (tests, CI, linters, diff visuel, déploiements preview) ; environnement (sandbox, CLI, permissions) ; persistance d'état (git, fichiers de progression) ; observabilité |
| **Semi-durable** | specs pour les features larges ; rôles de sous-agents pour du travail réellement parallèle ; gabarits de découpage |
| **Périssable** | incitations de comportement (« be thorough », « MUST use X ») ; planification ou revue imposées ; resets et comptes à rebours de contexte ; vérification imposée par consigne ; personas ; contournements propres à un modèle |

- **Tenir un « registre d'hypothèses » par composant** : hypothèse, date, modèle, résultat d'ablation, date de ré-évaluation.

### Gaps
- **Aucune étude longitudinale sur la durée de vie des composants de harness.**
- **Études empiriques sur AGENTS.md et CLAUDE.md** (utilité, coût) non vérifiables en session (arXiv bloqué, budget de recherche épuisé). Des travaux de début 2026, notamment d'ETH Zurich, seraient pertinents : à collecter.
- **Aucune preuve spécifique au travail projet hors code** (briefs, contenus, UX).

---

## 4. Tendances de capacité et implications sur la quantité de structure à construire

### Takeaway
Progression de l'horizon METR à 50 % (p50) :
- environ 1 h début 2025 (Claude 3.7 Sonnet) ;
- 12 à 15 h en février 2026 (Opus 4.6) ;
- 11 à 17 h mi-2026 (GPT-5.6 Sol, Mythos Preview ; chiffres de sources secondaires).

Le doublement récent est estimé à 3–4 mois, contre environ 7 mois sur 2019–2025.

Limites de ces chiffres :
- intervalles de confiance énormes ;
- suite de tâches peu fiable au-delà d'environ 16 h ;
- **horizon à 80 % (p80) autour d'1 h** pour la frontière de début 2026, selon notre approximation ;
- tâches surtout logicielles.

SWE-bench Verified est saturé et contaminé : OpenAI a cessé d'y reporter ses scores en février 2026. SWE-bench Pro et Terminal-Bench 2.x prennent le relais.

Conséquences :
- La structure qui compense un horizon court se déprécie en 1 à 2 générations.
- La fiabilité (p80+, pass^k) reste le facteur limitant : il faut investir dans la vérification plutôt que dans le pilotage.

### Cited Findings
- **METR, « Measuring AI Ability to Complete Long Tasks » (mars 2025).** L'horizon double « approximately every 7 months ». [preprint] (README du dépôt METR lu) — [arXiv 2503.14499](https://arxiv.org/abs/2503.14499) ; [METR/eval-analysis-public](https://github.com/METR/eval-analysis-public)
- **METR, Time Horizon 1.1 (29/01/2026).** Nouvelles tâches plus longues, tâches défectueuses retirées. Une analyse communautaire en déduit les temps de doublement suivants, à confirmer sur la source METR :
  - 188 jours sur toute la période ;
  - 129 jours depuis 2023 ;
  - 89 jours depuis 2024 (environ ×10 par an).
  - [blog METR / communauté] (extrait) — [METR TH1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1/) ; [LessWrong](https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year) ; [limites (METR, 22/01/2026)](https://metr.org/notes/2026-01-22-time-horizon-limitations/)
- **Mesures récentes, toutes de sources secondaires :**
  - Opus 4.6 : p50 d'environ **14,5 h (IC 95 % : 6 h – 98 h)** (février 2026).
  - Claude Mythos Preview : environ **17,4 h** (mai 2026).
  - GPT-5.6 Sol : environ **11,3 h** (juin 2026, évaluation pré-déploiement).
  - METR avertirait que la suite de tâches n'est pas fiable au-delà d'environ 16 h, et que les estimations sont sensibles au *cheating*.
  - [communauté] (extrait) — [X](https://x.com/AILeaksAndNews/status/2024928974795583855) ; [LessWrong](https://www.lesswrong.com/posts/WacuyurbABwNv8ziq/estimating-metr-time-horizons-for-claude-opus-4-6-and-gpt-5) ; [FutureSearch](https://futuresearch.ai/app/p/a/frontier-metr-time-horizon-2029) ; [METR](https://metr.org/time-horizons/)
- **Reproduction approximative sur les données publiques METR TH1.1** (régression logistique pondérée simple, **pas un chiffre METR**) :

  | Modèle | p50 | p80 |
  |---|---|---|
  | Claude 3.7 Sonnet | ≈ 1,0 h | ≈ 12 min |
  | GPT-5 | ≈ 3,4 h | ≈ 38 min |
  | Claude Opus 4.5 | ≈ 4,9 h | ≈ 49 min |
  | GPT-5.2 | ≈ 5,9 h | ≈ 66 min |
  | Claude Opus 4.6 | ≈ 12 h | ≈ 70 min |

  Données synchronisées le 2026-03-05 ; les modèles plus récents n'y figurent pas. [calcul interne] (lu) — [METR/eval-analysis-public](https://github.com/METR/eval-analysis-public)
- **SWE-bench Verified.**
  - 49 % avec Claude 3.5 Sonnet (janvier 2025) (lu) — [Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet).
  - 76,8 % avec un agent de 100 lignes (février 2026) (lu) — [leaderboards.json](https://github.com/SWE-bench/swe-bench.github.io/blob/master/data/leaderboards.json).
  - Anthropic : « frontier models are now nearing saturation at >80% » (lu) — [Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
  - Opus 4.6 (75,6 %) fait moins bien qu'Opus 4.5 (76,8 %) avec le même agent : l'écart est dans le bruit, signe de saturation [calcul interne].
- **OpenAI, « Why SWE-bench Verified no longer measures frontier coding capabilities » (février 2026).**
  - Audit d'un sous-ensemble de 27,6 % de problèmes souvent ratés : **au moins 59,4 % ont des tests défectueux**, qui rejettent des solutions correctes.
  - GPT-5.2, Claude Opus 4.5 et Gemini 3 Flash reproduisent les *gold patches* mot pour mot.
  - OpenAI recommande désormais la partie publique de SWE-bench Pro.
  - [blog fournisseur] (extrait) — [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) ; [X OpenAIDevs](https://x.com/OpenAIDevs/status/2026002219909427270)
- **Terminal-Bench.**
  - La v2.0 tourne via Harbor (« official harness ») [README] (lu) — [Harbor](https://github.com/harbor-framework/harbor) ; [terminal-bench](https://github.com/laude-institute/terminal-bench).
  - Leaderboards v2.1 (Snorkel, Artificial Analysis) : le haut du classement est vers 75–80 %, par exemple Opus 4.6 + ForgeCode à 79,8 % [communauté/benchmark] (extrait) — [Artificial Analysis](https://artificialanalysis.ai/evaluations/terminalbench-2-1).
- **Offre de modèles au 23/09/2026.**
  - Anthropic : Claude Opus 5.5 (4 $/20 $ par million de tokens), Opus 5, Sonnet 5, Fable 5/5.1, Mythos 5/5.1 (accès restreint, Project Glasswing, successeur de Mythos Preview) [doc officielle] (lu) — [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) ; [Fable 5 / Mythos 5](https://platform.claude.com/docs/en/models/fable-5/introducing-claude-fable-5-and-claude-mythos-5).
  - Fable 5, selon Anthropic : « particularly effective at end-to-end work that takes a person hours, days, or weeks ». Anthropic conseille de « restructuring harnesses to check on runs asynchronously » [chiffre/affirmation fournisseur] (lu).
  - OpenAI : GPT-5.6 (09/07), GPT-6 Astra (03/09), GPT-6 Sol et Luna (22/09) (extrait).
- **Dépendance de la structure à la capacité.** Les bénéfices multi-agents disparaissent au-delà d'environ 45 % de réussite en mono-agent (Google). HAL : la reasoning effort maximale dégrade souvent la précision. [preprints] (extrait) — [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) ; [HAL](https://arxiv.org/abs/2510.11977)

### Inferences
- **Durée de vie observée des instructions de comportement : 1 à 2 générations, soit 2 à 6 mois.**
  - Anthropic a retiré sprints et context resets entre novembre 2025 et mars 2026.
  - L'équipe Claude Code a retiré 80 % du system prompt pour Opus 5 (source secondaire).
  - Les prompts OmO écrits pour GPT-5.5 ont cassé avec GPT-5.6 en environ 2 mois.
  - En 2026, OpenAI seul a enchaîné trois sorties majeures entre juillet et septembre (GPT-5.6, GPT-6 Astra, GPT-6 Sol/Luna) : une ré-évaluation trimestrielle est un minimum.
- **Le p80 est 5 à 10 fois plus court que le p50.** Pour du travail client où la fiabilité prime, l'horizon utile reste d'environ 1 h de travail humain (début 2026). La structure de découpage et de vérification garde donc un rôle pour les tâches longues. Mais elle doit être **ancrée sur la vérification** (tests d'acceptation) et non sur le micro-pilotage du raisonnement.
- **Les benchmarks publics mesurent mal le travail d'agence.** Il faut une suite de tâches interne (cf. §5).

### Gaps
- **Pages METR officielles non lues** (metr.org bloqué) : chiffres TH1.1 exacts, mesures pour Opus 5.x, Fable, GPT-6.
- **Scores SWE-bench Pro actuels** (Scale AI) non collectés.
- **Changements de Terminal-Bench 2.1 par rapport à 2.0** inconnus.
- **Généralisation des horizons hors logiciel** (METR, « domains », 2025) non vérifiée.

---

## 5. Évaluer le « travail efficace » : métriques, benchmarks, frameworks, études, pièges, protocole

### Takeaway
L'efficacité est **multi-objectif** : succès (pass@1, pass^k), qualité (défauts, rework), coût (tokens, coût par tâche réussie), temps réel écoulé et **attention humaine** (interventions, minutes de supervision).

Les benchmarks publics sont contaminés, saturés et bruités (±3–6 pp). Les études de terrain divergent entre perception et mesure :
- METR 2025 : **19 % plus lents** alors que les développeurs se croyaient 20 % plus rapides.
- METR 2026 : protocole abandonné à cause des biais de sélection.
- DORA 2025 : débit en hausse, mais instabilité en hausse aussi.

Pour une petite équipe, un protocole crédible repose sur :
- 20 à 50 tâches issues de vrais tickets ;
- plusieurs essais appariés par condition ;
- des graders surtout déterministes ;
- un LLM-judge calibré contre des humains ;
- des intervalles de confiance ;
- une ré-exécution à chaque nouveau modèle.

### Cited Findings

**Guides et méthodologie**
- **Anthropic, « Demystifying evals for AI agents » (M. Grace, J. Hadfield, R. Olivares, J. De Jonghe ; 09/01/2026).**
  - Vocabulaire : task, trial, grader, transcript, outcome, evaluation harness, agent harness.
  - Graders code-based : « Fast, Cheap, Objective, Reproducible » mais « Brittle ». Model-based : flexibles, non déterministes, « Requires calibration ». Humains : référence, mais lents et coûteux.
  - pass@k contre pass^k : « By k=10, pass@k approaches 100% while pass^k falls to 0% ».
  - Démarrage : « 20-50 simple tasks drawn from real failures is a great start ». Critère d'une bonne tâche : « two domain experts would independently reach the same pass/fail verdict ». Un 0 % en pass@100 signale généralement une tâche cassée.
  - Distinguer evals de capacité (taux de réussite bas au départ) et de régression (proche de 100 %).
  - « You won't know if your graders are working well unless you read the transcripts. »
  - LLM-judge : le calibrer contre des humains et lui laisser une option « Unknown ». Isoler chaque essai dans un environnement propre.
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **Anthropic, « A statistical approach to model evaluations » (19/11/2024).**
  - Recommandations : SEM et IC 95 % ; erreurs standard clusterisées (« can be over three times as large as naive standard errors ») ; réduction de variance par ré-échantillonnage ; **différences appariées** ; analyse de puissance.
  - La corrélation entre modèles frontier sur les evals populaires va de 0,3 à 0,7.
  - [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/research/statistical-approach-to-model-evals)
- **Eval du système multi-agents d'Anthropic.** Démarrage avec environ 20 requêtes d'usage réel ; LLM-judge sur rubrique (exactitude factuelle, exactitude des citations, complétude, qualité des sources, efficacité des outils) ; des tests humains pour les cas limites. [blog fournisseur] (lu) — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **HAL.** Évaluation à coût contrôlé, frontières de Pareto entre précision et coût, analyse automatisée des logs d'agents. [peer-reviewed] (extrait) — [arXiv 2510.11977](https://arxiv.org/abs/2510.11977)

**Benchmarks utiles, et leurs limites**
- **SWE-bench Verified** : retiré par OpenAI (contamination, tests défectueux). Le leaderboard publie le coût par instance des runs mini-SWE-agent (0,07 à 0,75 $), ce qui permet de calculer un coût par succès (lu). **SWE-bench Pro** recommandé par OpenAI (extrait).
- **Terminal-Bench 2.0/2.1** via Harbor (lu/extrait).
- **METR** : horizons temporels (extrait).
- **Benchmarks de HAL au-delà du code** : USACO, AppWorld, CORE-bench, tau-bench (service client) (README lu) — [hal-harness](https://github.com/princeton-pli/hal-harness).

**Frameworks d'évaluation (statut vérifié au 23/09/2026)**
- **Inspect** (UK AI Security Institute) : plus de 200 evals prêtes à l'emploi. (README lu) — [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)
- **Harbor** (créateurs de Terminal-Bench) : « Evaluate arbitrary agents like Claude Code, OpenHands, Codex CLI ». Exécution parallèle en sandboxes (Daytona, Modal…), rollouts pour le RL. (README lu) — [harbor-framework/harbor](https://github.com/harbor-framework/harbor)
- **promptfoo** : « now part of OpenAI », reste open source sous licence MIT. (README lu) — [promptfoo](https://github.com/promptfoo/promptfoo)
- **Langfuse** : « since January 2026 we're part of ClickHouse », MIT hors dossiers `ee`. (README lu) — [langfuse](https://github.com/langfuse/langfuse)
- **HAL harness** : archivé en juillet 2026. (lu)
- **Braintrust, LangSmith, Arize Phoenix** : cités par Anthropic. « Many teams combine multiple tools, roll their own… » (lu ; statut de Braintrust non vérifié) — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Études de productivité en conditions réelles**
- **METR, RCT (10/07/2025).** Développeurs open source expérimentés : **19 % plus lents** avec l'IA, alors qu'ils s'estimaient **20 % plus rapides** (extrait). Taille : 16 développeurs, 246 tâches (non vérifié). [preprint] — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- **METR, « We are Changing our Developer Productivity Experiment Design » (24/02/2026).**
  - Cohorte démarrée en août 2025 : 10 anciens participants et 47 nouveaux, soit 57 développeurs et plus de 800 tâches.
  - Résultat brut : **−4 % (IC −15 % à +9 %)**. Le sens de la convention est ambigu dans l'extrait.
  - Biais de sélection : 30 à 50 % des développeurs n'ont pas soumis certaines tâches qu'ils refusaient de faire sans IA ; rémunération passée de 150 à 50 $/h ; mesure du temps peu fiable quand plusieurs agents tournent en parallèle.
  - METR pense que les développeurs sont « likely more sped up » début 2026, mais que ses données n'en sont qu'une « very weak evidence ».
  - [blog METR] (extrait) — [METR](https://metr.org/blog/2026-02-24-uplift-update/) ; [PDF](https://modern-genai-se.github.io/f2026/assets/paperPDFs/becker-metr-design-update.pdf)
- **DORA 2025 (N. Harvey, D. DeBellis ; 23/09/2025).**
  - Environ 5 000 répondants et plus de 100 h de données qualitatives.
  - 90 % utilisent l'IA ; plus de 80 % pensent qu'elle a augmenté leur productivité ; **30 % font peu ou pas confiance** au code généré.
  - Formule clé : « AI doesn't fix a team; it amplifies what's already there ».
  - L'adoption de l'IA est désormais liée à un débit de livraison plus élevé, mais toujours à **plus d'instabilité** (extrait).
  - Le rapport propose un AI Capabilities Model en 7 capacités (liste non récupérée).
  - [rapport d'enquête] (lu en partie) — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) ; [PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
- **Anthropic, usage interne (02/12/2025).**
  - Méthode : 132 personnes interrogées, 53 entretiens, 200 000 transcripts Claude Code.
  - Claude intervient dans 59 % du travail (28 % un an plus tôt), pour un gain de productivité **auto-déclaré** de +50 % (20 % un an plus tôt).
  - 27 % du travail assisté n'aurait pas été fait autrement.
  - Autonomie accrue : tool calls consécutifs de 9,8 à 21,2 (+116 %), tours humains de 6,2 à 4,1 (−33 %).
  - Seulement 0 à 20 % du travail est « fully delegable ».
  - Biais reconnus par les auteurs : désirabilité sociale, rappel, sélection.
  - [recherche fournisseur, auto-déclaratif] (lu) — [Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic)

**Pièges**
- **Contamination et tests défectueux** : SWE-bench Verified (OpenAI, extrait).
- **Bruit d'infrastructure** : ±1,5 à 6 pp (Anthropic, lu).
- **Non-déterminisme** : imposer pass^k et des essais multiples (Anthropic, lu).
- **Erreurs standard sous-estimées** sans clustering (×3) (lu).
- **Plus d'effort n'est pas toujours mieux** : l'effort maximal dégrade souvent la précision (HAL, extrait).
- **Biais de sélection et perception contre mesure** (METR 2025/2026, DORA, Anthropic interne).
- **Biais des LLM-judges** : position, verbosité, auto-préférence (Zheng et al. 2023, [arXiv 2306.05685](https://arxiv.org/abs/2306.05685) ; Panickssery et al. 2024, [arXiv 2404.13076](https://arxiv.org/abs/2404.13076) ; non vérifiés).
- **Graders qui sur-signalent** : « A reviewer prompted to find gaps will usually report some, even when the work is sound… Chasing every finding leads to over-engineering » [doc officielle] (lu) — [Claude Code](https://code.claude.com/docs/en/best-practices).
- **Graders trop littéraux** : Opus 5 applique au pied de la lettre « only report high-severity issues », d'où la recommandation de faire tout remonter puis de filtrer dans une passe séparée (lu).
- **Cheating et raccourcis** : sensibilité des horizons METR au cheating (extrait) ; lecture des transcripts obligatoire (Anthropic, lu).

### Inferences
Protocole interne proposé pour une petite équipe (synthèse de ce qui précède) :

1. **Suite de tâches.**
   - 20 à 50 tâches tirées de tickets clients passés : bug fix, feature front ou back, intégration, migration, contenu.
   - Chacune avec un critère d'acceptation exécutable (tests, diff visuel, checklist validée par deux experts).
   - Une partie gardée privée et renouvelée (anti-contamination).
2. **Conditions appariées, à modèle et effort constants.**
   - (A) CLI nu (Claude Code ou Codex) avec un AGENTS.md minimal.
   - (B) Même configuration + connaissance projet durable.
   - (C) Harness lourd (OmO, BMAD, spec-kit…).
   - Puis croiser avec 2 à 3 modèles.
   - Ablation d'un composant à la fois pour le harness retenu.
3. **Essais.** k ≥ 3 à 5 par tâche et par condition. Rapporter pass@1 moyen **et** pass^k, avec différences appariées, erreurs standard clusterisées par tâche, IC à 95 % et analyse de puissance. Traiter tout écart inférieur à environ 3 pp comme du bruit.
4. **Métriques.**
   - Succès.
   - Tokens (entrée et sortie, part du system prompt et des outils), coût en $ et coût par succès.
   - Temps réel écoulé et temps jusqu'à la première modification.
   - Nombre d'interventions humaines (relances, corrections, validations) et minutes d'attention.
   - Rework : lignes modifiées en revue, réouvertures sous 14 jours.
   - Défauts : warnings d'analyse statique, échecs post-merge.
   - Note de qualité en aveugle sur rubrique.
5. **Grading.** D'abord des graders code-based. LLM-judge sur rubrique calibré contre 20 à 30 notations humaines, avec une option « Unknown ». Contrôle humain de 10 à 20 %. Lecture des transcripts.
6. **Infrastructure.** Conteneurs isolés à ressources fixées (Harbor ou Inspect), traces conservées (Langfuse, Braintrust ou Phoenix).
7. **Cadence.** Ré-exécution complète à chaque nouveau modèle ou nouvelle version majeure d'outil (suite de régression), plus un registre d'hypothèses par composant (cf. §3).
8. **Validation terrain.** Randomiser des tickets réels entre conditions, comme METR, avec les biais de sélection en tête. Suivre dans le temps le débit **et** l'instabilité (DORA).

### Gaps
- **Études de productivité 2026** au-delà de METR et d'Anthropic : non collectées (budget épuisé). Titres repérés mais non lus : METR « We spent 2 hours working in the future » (19/03/2026) ; AI Futures « Q2.5 2026 Timelines Update: Uplift and Revenue ».
- **DORA 2026** non vérifié.
- **Benchmarks pour le travail projet hors code** (briefs, specs, UX, contenu) : aucun identifié. Il faudra des rubriques internes.
- **Métrique « cost-of-pass »** formalisée (Erol et al., 2025) non vérifiée.
- **Noms des 7 capacités DORA** non récupérés.

---

## Implications pour le POC / questions ouvertes

- **H1.** Avec les modèles de septembre 2026 (GPT-5.6/6, Claude Opus 5.x, Fable), un CLI nu associé à une connaissance projet durable égale ou bat un harness d'orchestration lourd sur les tâches d'agence typiques, pour moins de temps et de tokens.
  - Premier cas pilote : reproduire le cas « GPT-5.6 Sol + OmO, 4 h » contre « prompt unique, moins d'1 h », avec k ≥ 3.
  - Instrumenter les rounds Plan/Metis/Momus et le nombre de sous-agents lancés.
- **H2.** La valeur résiduelle d'un harness se concentre dans la **vérification et l'environnement** (tests d'acceptation, déploiements preview, diff visuel, CLI), pas dans les instructions de comportement. À tester par ablation, composant par composant.
- **H3.** Les instructions de comportement ont une demi-vie d'environ une génération de modèle. À tester par ré-exécution de la suite à chaque sortie de modèle, avec un registre d'hypothèses.
- **H4.** Un harness peut rester rentable comme **levier de coût** : un modèle bon marché avec harness contre un modèle frontier nu (cf. MiniMax M2.5 à 0,07 $/instance, Self-Harness). À mesurer en coût par succès.
- **Questions ouvertes.**
  - Comment mesurer de façon fiable le coût en attention humaine ?
  - Comment évaluer les livrables non-code ?
  - Les comportements varient par famille de modèles (GPT-5.6 conservateur et orienté outils, Opus 5 qui sur-vérifie) : faut-il des configurations par modèle, ou une configuration minimale commune ?
  - Quelle fréquence de ré-évaluation est soutenable ?
  - Contraintes clients : rétention de 30 jours et pas de zero data retention sur Fable et Mythos, ce qui compte dans le choix des modèles pour des projets clients.
