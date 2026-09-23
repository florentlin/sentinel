# A3 — Agnosticité

> **QR3** — Quel socle reste portable entre Claude Code, Codex, OpenCode et l'API directe ?
>
> Revue : 2026-09-23 · Collecte : [a3](collecte/2026-09-23/a3-agnosticite.md), [outils §1](collecte/2026-09-23/outils-ecosysteme.md)

## Constats

1. **Trois couches sont standardisées de fait.**
   - `AGENTS.md` pour les instructions, gouverné par l'Agentic AI Foundation (Linux Foundation) depuis 2025-12.
   - Agent Skills (`SKILL.md`) pour les capacités chargées à la demande : spec ouverte d'origine Anthropic, sans fondation, 46 clients.
   - MCP pour les outils, lui aussi à l'AAIF ; spec 2026-07-28, sans état.

   Le protocole ACP relie éditeurs et agents. A2A et AG-UI ne concernent pas les agents de code. [aaif-2025, agentskills-spec, mcp-2026-spec, acp — C]
2. **Claude Code ne lit `AGENTS.md` qu'en repli.** Depuis la v2.1.277 (2026-09-18), il le lit seulement en l'absence de tout `CLAUDE.md`. Ce repli ne fonctionne ni sur Bedrock ni chez les autres fournisseurs tiers, ni quand la télémétrie est coupée. Un `CLAUDE.md` contenant `@AGENTS.md` reste la voie robuste. [claudecode-memory — C]
3. **Les standards fixent des formats, pas des sémantiques.** Des `AGENTS.md` imbriqués sont concaténés par Claude Code, Codex (plafond de 32 Kio) et Gemini. OpenCode prend le premier fichier trouvé ; Copilot, le plus proche. Une même arborescence produit donc un contexte différent selon l'outil. [a3, Q2 — C]
4. **`.agents/skills/` est l'emplacement le plus partagé** (Codex, OpenCode, Gemini CLI, Copilot). Claude Code ne documente que `.claude/skills/`. Ses extensions de frontmatter provoquent des erreurs bloquantes hors de Claude Code : les skills communs doivent s'en tenir aux 6 champs de la spec. [agentskills-spec, claudecode-skills — C]
5. **Hooks, sous-agents et commandes divergent.**
   - Hooks : 33 événements chez Claude Code, 12 chez Codex, 11 aux noms différents chez Gemini ; plugins JavaScript chez OpenCode.
   - Sous-agents : en TOML chez Codex, en Markdown ailleurs.
   - Commandes : elles convergent vers les skills.

   Les hooks ne peuvent donc pas porter une règle de sécurité commune. [a3, Q2 et Q5 — C]
6. **Les modèles ne sont pas interchangeables.** Claude Code n'accepte que Claude. Codex n'accepte que la Responses API d'OpenAI. OpenCode revendique plus de 75 fournisseurs. Utiliser un abonnement Claude Pro ou Max dans un outil tiers est interdit ; OpenCode a perdu cet accès entre janvier et mars 2026. [claudecode-gateway, codex-config, opencode-providers — C/D]
7. **La couche API converge sans devenir compatible.** Convergences : niveaux d'effort (`low` à `max`), points de cache explicites (4 au plus), sorties structurées strictes. Écarts : gestion de l'état (raisonnement chiffré chez OpenAI), format des appels d'outils, cache (durées de vie, prix, rétention de 24 h par défaut chez OpenAI hors zéro rétention). Les couches d'abstraction perdent les fonctions avancées : Anthropic qualifie sa compatibilité OpenAI de « not production-ready ». [anthropic-openai-compat, openai-openapi, openai-agents-sdk — C]
8. **L'outillage de synchronisation n'est plus nécessaire pour les instructions**, grâce aux migrations natives (`/import` de Claude Code, migration de Codex) et aux replis de lecture. Il le reste pour MCP, les hooks et les permissions : rulesync couvre environ 50 cibles, mais a publié 17 versions majeures en 15 mois. [rulesync, ruler — D]
9. **L'écosystème change vite.** Depuis mi-2026 : Roo Code a fermé ; Gemini CLI n'est plus servi aux comptes grand public, remplacé par un CLI propriétaire ; Windsurf est devenu Devin Desktop ; Cursor a été racheté par SpaceX ; Continue a rejoint Cursor. Investir dans un outil précis est risqué ; investir dans des fichiers standard l'est peu. [outils, §1 — C/D]

## Architecture portable proposée

Un socle suffisant à lui seul, plus des adaptateurs minces, générés et testés, qui n'améliorent que l'ergonomie.

| Élément | Socle | Adaptateurs |
|---|---|---|
| Instructions | `AGENTS.md` à la racine (imbriqués si besoin), sans syntaxe d'import, moins de 32 Kio au total | `CLAUDE.md` = `@AGENTS.md` ; Gemini : `context.fileName` |
| Skills | `.agents/skills/`, spec stricte (6 champs) | Copie ou lien vers `.claude/skills/` (lien à valider) ; variantes propres à Claude Code |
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
  - Claude Code suit-il un lien symbolique dans `.claude/skills/` ?
  - Combien coûte la maintenance des adaptateurs au rythme actuel de l'écosystème ?
  - Que perd-on quand une fonction absente d'un outil est simulée par une instruction textuelle ?
