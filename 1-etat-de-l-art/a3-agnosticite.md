# A3 — Agnosticité

> **QR3** — Quel socle reste portable entre Claude Code, Codex, OpenCode et l'API directe ?
>
> Revue : 2026-09-24 · Collecte : [a3](collecte/2026-09-23/a3-agnosticite.md), [outils §1](collecte/2026-09-23/outils-ecosysteme.md), [vérification](collecte/2026-09-24/verif-a3-agnosticite.md)

## Constats

1. **Trois couches sont standardisées de fait.**
   - `AGENTS.md` (instructions), à l'Agentic AI Foundation (Linux Foundation) depuis sa création (2025-12-09).
   - Agent Skills (`SKILL.md`, capacités à la demande) : spec ouverte d'origine Anthropic, sans fondation, 46 clients au 2026-09-24.
   - MCP (outils), lui aussi à l'AAIF ; sa révision 2026-07-28 rend le protocole sans état, pas les applications.

   ACP relie éditeurs et agents ; parmi les agents étudiés, seul Gemini CLI utilise A2A ; AG-UI vise les interfaces d'applications. [aaif-2025, agentskills-spec, mcp-2026-spec, acp, gemini-cli-docs, ag-ui — C]
2. **Claude Code ne lit `AGENTS.md` qu'en repli.** Depuis la v2.1.277 (2026-09-18), il lit les `AGENTS.md`, imbriqués compris, faute de `CLAUDE.md` de projet ([capture](../2-poc/capture/README.md)) ; lire les deux se règle hors du dépôt. Sur Bedrock, chez les autres fournisseurs tiers et sans télémétrie, ce repli n'existe que depuis la v2.1.281 (2026-09-23, selon la doc). `CLAUDE.md` = `@AGENTS.md` reste la voie robuste, sans double lecture. [claudecode-memory, claudecode-changelog — C]
3. **Les standards fixent des formats, pas des sémantiques.** Claude Code, Codex, Gemini CLI et OpenCode concatènent les `AGENTS.md` imbriqués, mais Codex s'arrête au dossier de lancement (32 Kio cumulés par défaut), quand les autres ajoutent ceux des sous-dossiers consultés, le plus proche en premier chez OpenCode. Copilot privilégie le plus proche. Une même arborescence donne donc des contextes différents. [claudecode-memory, codex-docs, gemini-cli-docs, opencode-docs, copilot-docs — C]
4. **`.agents/skills/` est l'emplacement le plus partagé** (Codex, OpenCode, Gemini CLI, Copilot). Claude Code ne lit que `.claude/skills/`, qu'OpenCode et Copilot lisent aussi. L'upload sur claude.ai et la Skills API rejettent tout champ hors des 6 de la spec ; Codex et OpenCode l'ignorent. Les skills communs doivent donc s'en tenir à ces 6 champs. [agentskills-spec, claudecode-skills, codex-docs, opencode-docs, gemini-cli-docs, copilot-docs — C]
5. **Hooks, sous-agents et commandes divergent.**
   - Hooks : 33 événements chez Claude Code ; 12 chez Codex, dont 11 de même nom ; 11 chez Gemini CLI, dont 8 propres ; plugins JavaScript chez OpenCode.
   - Sous-agents : TOML chez Codex, Markdown ailleurs.
   - Commandes : absorbées par les skills chez Claude Code et Codex, gardées chez OpenCode et Gemini CLI.

   Les hooks ne peuvent donc pas porter une règle de sécurité commune. [claudecode-hooks, claudecode-skills, claudecode-subagents, codex-docs, gemini-cli-docs, opencode-agents, opencode-docs — C]
6. **Les modèles ne sont pas interchangeables.** Claude Code ne prend en charge que Claude, même via une gateway. Codex n'accepte que le protocole Responses, d'OpenAI ou d'un fournisseur compatible. OpenCode revendique plus de 75 fournisseurs. Anthropic interdit aux outils tiers d'utiliser l'abonnement Claude ; il a bloqué OpenCode (presse du 2026-01-09), qui n'embarque plus ses plugins d'accès depuis la v1.3.0 (2026-03-22). [claudecode-gateway, claudecode-legal, codex-config, opencode-providers — C ; venturebeat-2026-oauth — D]
7. **La couche API converge sans devenir compatible.** Convergences : niveaux d'effort (`low` à `max`), sorties structurées strictes et, chez OpenAI depuis GPT-5.6, points de cache explicites (4 au plus) et prix du cache de 5 min d'Anthropic (écriture ×1,25, lecture ×0,1). Écarts : état (raisonnement chiffré chez OpenAI), appels d'outils, durée du cache (Anthropic 5 min ou 1 h, OpenAI 30 min au moins), rétention de 24 h par défaut chez OpenAI avant GPT-5.6. Les couches d'abstraction perdent les fonctions avancées : Anthropic ne juge sa compatibilité OpenAI ni durable ni prête pour la production ; OpenAI dit « best-effort, beta » les adaptateurs tiers de son Agents SDK. [anthropic-effort-doc, anthropic-caching-doc, anthropic-openai-compat, openai-api-guides, openai-agents-sdk — C]
8. **L'outillage de synchronisation n'est plus nécessaire pour les instructions**, grâce aux replis de lecture et aux `/import` de Claude Code (indisponible chez les fournisseurs tiers et sans télémétrie) et de Codex. Ces imports sont ponctuels : MCP, hooks et permissions demandent encore un générateur. rulesync couvre environ 50 cibles, mais a publié 18 versions majeures du 2025-09-16 au 2026-09-24. [claudecode-memory, claudecode-features, codex-docs — C ; rulesync, ruler — D]
9. **L'écosystème change vite.** Roo Code a fermé (2026-05-15) ; Gemini CLI n'est plus servi aux comptes grand public (2026-06-18), remplacé par Antigravity CLI, propriétaire ; Windsurf est devenu Devin Desktop (2026-06-02) ; Continue a rejoint Cursor (2026-06) ; SpaceX a racheté Cursor (2026-08-14). Investir dans un outil précis est risqué ; dans des fichiers standard, peu. [roocode-shutdown, google-2026-antigravity-cli, cognition-2026-devindesktop, continue-cursor, cursor-2026-spacex — C]

## Architecture portable proposée

Un socle suffisant à lui seul, plus des adaptateurs minces, générés et testés, qui n'améliorent que l'ergonomie.

| Élément | Socle | Adaptateurs |
|---|---|---|
| Instructions | `AGENTS.md` racine (imbriqués si besoin), sans syntaxe d'import, moins de 32 Kio au total | `CLAUDE.md` = `@AGENTS.md` à côté de chaque `AGENTS.md` ; Gemini : `context.fileName` |
| Skills | `.agents/skills/`, spec stricte (6 champs) | Lien ou copie vers `.claude/skills/` ; variantes propres à Claude Code |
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
