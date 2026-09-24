# A3 — Agnosticité

> **QR3** — Quel socle reste portable entre Claude Code, Codex, OpenCode et l'API directe ?
>
> Revue : 2026-09-24 · Collecte : [a3](collecte/2026-09-23/a3-agnosticite.md), [outils §1](collecte/2026-09-23/outils-ecosysteme.md), [vérification](collecte/2026-09-24/verif-a3-agnosticite.md)

## Constats

1. **Trois couches sont standardisées de fait.**
   - `AGENTS.md` pour les instructions, gouverné par l'Agentic AI Foundation (Linux Foundation) depuis sa création, le 2025-12-09.
   - Agent Skills (`SKILL.md`) pour les capacités chargées à la demande : spec ouverte d'origine Anthropic, sans fondation, 46 clients listés au 2026-09-24.
   - MCP pour les outils, lui aussi à l'AAIF. Sa révision courante, 2026-07-28, a un noyau sans état : plus de handshake `initialize` ni de session `Mcp-Session-Id` ; chaque requête porte sa version et ses capacités, et l'état applicatif passe par des identifiants explicites.

   Le protocole ACP relie éditeurs et agents. Parmi les agents étudiés, seul Gemini CLI utilise A2A, pour des sous-agents distants. AG-UI relie les agents aux interfaces d'applications, pas aux agents de code. [aaif-2025, agentskills-spec, mcp-2026-spec, acp, gemini-cli-docs, ag-ui — C]
2. **Claude Code ne lit `AGENTS.md` qu'en repli.** Depuis la v2.1.277 (2026-09-18), il le lit par défaut seulement en l'absence de `CLAUDE.md`, `.claude/CLAUDE.md` ou `CLAUDE.local.md` dans le dossier courant ou au-dessus ; `~/.claude/CLAUDE.md` ne compte pas. Lire les deux se règle côté utilisateur ou administrateur, pas dans le dépôt. Sur Bedrock, chez les autres fournisseurs tiers et sans télémétrie, ce repli n'existe que depuis la v2.1.281 (2026-09-23, selon la doc). Il manque encore si le plugin intégré `agents-md` est désactivé, et parfois à la première session après une mise à niveau depuis la v2.1.276 ou antérieure. Un `CLAUDE.md` contenant `@AGENTS.md` reste la voie robuste, sans double lecture. [claudecode-memory, claudecode-changelog — C]
3. **Les standards fixent des formats, pas des sémantiques.** Claude Code, Codex, Gemini CLI et OpenCode concatènent les `AGENTS.md` imbriqués, mais pas de la même façon :
   - Codex ne lit que de la racine du projet au dossier de lancement, un fichier par dossier (`AGENTS.override.md` d'abord), dans un plafond cumulé de 32 Kio par défaut ;
   - Claude Code, Gemini CLI et OpenCode ajoutent ceux des sous-dossiers quand l'agent y lit un fichier ; OpenCode place le plus proche en premier ;
   - chez Claude Code, un `CLAUDE.md` à la racine écarte par défaut tous les `AGENTS.md`, imbriqués compris.

   Copilot, lui, donne la priorité au plus proche. Une même arborescence produit donc un contexte différent selon l'outil. [claudecode-memory, codex-docs, gemini-cli-docs, opencode-docs, copilot-docs — C]
4. **`.agents/skills/` est l'emplacement le plus partagé** (Codex, OpenCode, Gemini CLI, Copilot). Claude Code ne lit que `.claude/skills/` ; sa doc y décrit des liens symboliques par skill, pas un lien sur le dossier entier. OpenCode et Copilot lisent aussi `.claude/skills/`. L'upload sur claude.ai et la Skills API rejettent tout champ hors des 6 de la spec (erreur bloquante) ; Codex et OpenCode ignorent les champs inconnus. Les skills communs doivent donc s'en tenir aux 6 champs. [agentskills-spec, claudecode-skills, codex-docs, opencode-docs, gemini-cli-docs, copilot-docs — C]
5. **Hooks, sous-agents et commandes divergent.**
   - Hooks : 33 événements chez Claude Code ; 12 chez Codex, dont 11 aux noms de Claude Code ; 11 chez Gemini CLI, dont 8 aux noms propres ; plugins JavaScript chez OpenCode.
   - Sous-agents : en TOML chez Codex, en Markdown ailleurs.
   - Commandes : Claude Code les a fondues dans les skills et Codex les a dépréciées à leur profit ; OpenCode (Markdown) et Gemini CLI (TOML) gardent les leurs.

   Les hooks ne peuvent donc pas porter une règle de sécurité commune. [claudecode-hooks, claudecode-skills, claudecode-subagents, codex-docs, gemini-cli-docs, opencode-agents, opencode-docs — C]
6. **Les modèles ne sont pas interchangeables.** Claude Code ne prend en charge que Claude : le routage vers d'autres modèles par une gateway est « not supported ». Codex n'accepte que le protocole Responses, servi par OpenAI ou par un fournisseur compatible (Bedrock, Ollama, LM Studio). OpenCode revendique plus de 75 fournisseurs (chiffre éditeur). Anthropic réserve l'authentification par abonnement Claude (Free, Pro, Max) à Claude Code et à ses applications, et interdit aux outils tiers d'y faire passer des requêtes. Il a bloqué OpenCode en janvier 2026 (presse du 2026-01-09) ; OpenCode n'embarque plus ses plugins d'accès depuis la v1.3.0 (2026-03-22). [claudecode-gateway, claudecode-legal, codex-config, opencode-providers — C ; venturebeat-2026-oauth — D]
7. **La couche API converge sans devenir compatible.** Convergences : niveaux d'effort (`low` à `max`), points de cache explicites (4 au plus ; chez OpenAI depuis GPT-5.6), sorties structurées strictes, prix du cache (écriture ×1,25 et lecture ×0,1 pour le cache de 5 min d'Anthropic et chez OpenAI depuis GPT-5.6, hors exceptions). Écarts : gestion de l'état (raisonnement chiffré chez OpenAI), format des appels d'outils, durée de vie du cache (5 min ou 1 h chez Anthropic, 30 min au moins chez OpenAI), rétention (24 h par défaut hors zéro rétention pour les modèles OpenAI antérieurs à GPT-5.6). Les couches d'abstraction perdent les fonctions avancées : Anthropic juge sa compatibilité OpenAI « not considered a long-term or production-ready solution », et OpenAI qualifie de « best-effort, beta » les adaptateurs LiteLLM et Any-LLM de son Agents SDK. [anthropic-effort-doc, anthropic-caching-doc, anthropic-openai-compat, openai-api-guides, openai-agents-sdk — C]
8. **L'outillage de synchronisation n'est plus nécessaire pour les instructions**, grâce aux replis de lecture et aux imports natifs : `/import` de Claude Code (indisponible chez les fournisseurs tiers et sans télémétrie) et de Codex (depuis Claude Code ou Cursor). Ces imports sont des copies ponctuelles : un générateur reste utile pour MCP, les hooks et les permissions. rulesync couvre environ 50 cibles, mais a publié 18 versions majeures en un an (1.0.0 le 2025-09-16, 18.0.0 le 2026-09-24). [claudecode-memory, claudecode-features, codex-docs — C ; rulesync, ruler — D]
9. **L'écosystème change vite.** Entre 2026-05 et 2026-08 : Roo Code a fermé (2026-05-15) ; Gemini CLI n'est plus servi aux comptes grand public depuis le 2026-06-18, remplacé par Antigravity CLI, propriétaire ; Windsurf est devenu Devin Desktop (2026-06-02) ; Continue a rejoint Cursor (2026-06) ; Cursor a été racheté par SpaceX (2026-08-14). Investir dans un outil précis est risqué ; investir dans des fichiers standard l'est peu. [roocode-shutdown, google-2026-antigravity-cli, cognition-2026-devindesktop, continue-cursor, cursor-2026-spacex — C]

## Architecture portable proposée

Un socle suffisant à lui seul, plus des adaptateurs minces, générés et testés, qui n'améliorent que l'ergonomie.

| Élément | Socle | Adaptateurs |
|---|---|---|
| Instructions | `AGENTS.md` à la racine (imbriqués si besoin), sans syntaxe d'import, moins de 32 Kio au total | `CLAUDE.md` = `@AGENTS.md` dans chaque dossier qui a un `AGENTS.md` ; Gemini : `context.fileName` |
| Skills | `.agents/skills/`, spec stricte (6 champs) | Lien ou copie vers `.claude/skills/` (seul le lien par skill est documenté) ; variantes propres à Claude Code |
| MCP | Liste canonique ; serveurs HTTP distants avec OAuth, versions épinglées | Générée vers `.mcp.json`, `.codex/config.toml`, `opencode.json` |
| Hooks | Quelques événements communs ; scripts autonomes | Un adaptateur de format par outil ; jamais porteurs de sécurité |
| Sous-agents | Markdown | TOML pour Codex |
| Modèle et effort | Table tâche → modèle × effort ([A5](a5-adaptation-modeles.md)) | Configuration propre à chaque outil |
| API directe | Abstraction multi-fournisseurs (Pydantic AI, AI SDK) | SDK natifs pour le cache, l'effort et les sorties strictes |
| Sécurité | Conteneur, proxy de sortie, politique centrale ([A9](a9-securite.md)) | Réglages natifs en seconde couche |

## Pour le POC

- **Mesures :** parité du contexte réellement chargé par outil, taux de déclenchement des skills, coût et taux de cache, parité des garde-fous sur des scénarios de commande interdite, temps de mise en place d'un nouveau projet.
- **Questions ouvertes :**
  - Quel est l'effet réel des sémantiques de hiérarchie ?
  - Le lien sur le dossier `.claude/skills` entier, non documenté, fonctionne en v2.1.281 ([capture](../2-poc/capture/README.md)) : tient-il d'une version à l'autre ?
  - Combien coûte la maintenance des adaptateurs au rythme actuel de l'écosystème ?
  - Que perd-on quand une fonction absente d'un outil est simulée par une instruction textuelle ?
