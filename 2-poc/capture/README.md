# Capture du contexte chargé

Montre ce que chaque CLI envoie réellement au modèle, sans clé ni appel payant : un faux serveur local ([`mock.py`](mock.py)) enregistre les requêtes et répond « OK ». Sert à l'expérience E3 ([protocole](../protocol.md)) et à valider les adaptateurs du [gabarit](../template/).

## Utilisation

```sh
./run-all.sh [SORTIE]                       # variantes du gabarit × CLI installés, puis résumé
./capture.sh codex ../gabarit /tmp/c.jsonl  # une capture (claude, claude-bedrock, claude-vertex, codex, opencode)
python3 summary.py ../gabarit /tmp/*.jsonl  # AGENTS.md chargé ? skills listés ?
```

Chaque CLI tourne avec un environnement vide et un `HOME` jetable. Les captures contiennent les prompts système des outils : ne pas les committer.

## Résultats du 2026-09-24

Versions : Claude Code 2.1.281, Codex CLI 0.156.1, OpenCode 1.18.32. Une requête « Reply with OK. » par cas.

| Variante du gabarit | Claude Code | Codex | OpenCode |
|---|---|---|---|
| Complète : `CLAUDE.md` = `@AGENTS.md`, lien `.claude/skills` | `AGENTS.md` chargé, 5/5 skills | chargé, 5/5 | chargé, 5/5 |
| Sans `CLAUDE.md` | chargé (repli), 5/5 | chargé, 5/5 | chargé, 5/5 |
| `CLAUDE.md` qui n'importe pas `AGENTS.md` | **non chargé**, 5/5 | chargé, 5/5 | chargé, 5/5 |
| Sans le lien `.claude/skills` | chargé, **0/5** | chargé, 5/5 | chargé, 5/5 |
| Skills seulement dans `.claude/skills/` | chargé, 5/5 | chargé, **0/5** | chargé, 5/5 |

- **Skills.** Claude Code ne lit pas `.agents/skills/`, et Codex ne lit pas `.claude/skills/`. Le lien `.claude/skills` → `../.agents/skills` suffit, bien que la [documentation](https://code.claude.com/docs/en/skills) ne décrive que des liens par skill. OpenCode lit les deux dossiers et ne liste chaque skill qu'une fois.
- **Repli `AGENTS.md` de Claude Code.** Sans `CLAUDE.md`, il a fonctionné dans les quatre configurations testées : API directe, télémétrie et trafic non essentiel coupés, Bedrock, Vertex. Un `CLAUDE.md` qui n'importe pas `AGENTS.md` le masque.
- **Budget de la liste des skills.** Chez Claude Code, il vaut 1 % de la fenêtre de contexte, avec un repli à 8 000 caractères ([variables d'environnement](https://code.claude.com/docs/en/env-vars), `SLASH_COMMAND_TOOL_CHAR_BUDGET`). Avec les 12 skills fournis par cette installation, en mode Bedrock ou Vertex (sans la fenêtre de 1 M tokens annoncée en API directe), 2 des 5 skills du gabarit étaient listés sans description, donc sans déclencheur pour le modèle.
- **Différences mineures.** Claude Code retire les commentaires HTML d'`AGENTS.md` ; Codex et OpenCode les transmettent. OpenCode envoie une requête de plus par session, pour le titre.
- **Préfixe fixe**, en Ko de JSON pour la requête principale : Claude Code 82, Codex 42, OpenCode 33. C'est un ordre de grandeur : il dépend des outils activés et ne se convertit pas directement en tokens.

## Limites

Aucune tâche réelle n'est exécutée : le banc vérifie ce qui est chargé, pas ce que le modèle en fait. L'installation de Claude Code de cet environnement fournit ses propres skills et outils. Les résultats valent pour ces versions et sont à rejouer à chaque mise à jour.
