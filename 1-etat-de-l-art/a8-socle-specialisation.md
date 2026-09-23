# A8 — Socle et spécialisation

> **QR8** — Quel socle commun, et quelle mise en place par typologie de projet ?
>
> Revue : 2026-09-23 · Collecte : [outils §2–3](collecte/2026-09-23/outils-ecosysteme.md)

## Constats

1. **Aucune méthode n'a de taxonomie de types de projet** (site vitrine, e-commerce, application mobile…). Elles spécialisent par douze mécanismes génériques :
   - instructions hiérarchiques, constitution et presets de gouvernance ;
   - bundles par rôle, modules de domaine, profils de stack, personas surchargeables ;
   - skills, workflows surchargeables par le dépôt, cérémonie adaptée à la taille du changement ;
   - routage de modèle par rôle, mémoire persistante, distribution sur plusieurs harnesses.

   [outils, §3 — C/D]
2. **Les plus proches d'un « socle + packs »** : les presets et bundles de Spec Kit, les modules de BMAD (avec des personas surchargeables sans changer leur identité), les profils de stack d'Agent OS, les packs de workflows d'Archon (le dépôt remplace le défaut) et les plugins Claude Code. Ces derniers s'évaluent avec ou sans plugin (`claude plugin eval`), un protocole réutilisable pour mesurer la valeur d'une spécialisation. [speckit, bmad, agent-os, archon, claudecode-plugins — C/D]
3. **Les méthodes convergent vers des skills portables**, avec `AGENTS.md`, MCP et des artefacts Markdown versionnés. Elles se distribuent sur de nombreux outils : Superpowers 15, BMAD 42, OpenSpec plus de 30. [superpowers, bmad, openspec — D]
4. **Le « type de projet » combine quatre axes indépendants** : domaine, stack, gouvernance et risque, taille du changement. Une typologie d'agence serait une combinaison de ces axes (inférence de la collecte). [outils, §3 — D]
5. **La rigueur a un coût de cérémonie.**
   - Spec Kit est lourd ; ses propres issues le décrivent comme une « illusion of work », sans chemin léger pour les petites tâches, et ses specs sont difficiles à faire évoluer.
   - Kiro a produit 4 user stories et 16 critères d'acceptation pour un petit bug.
   - OpenSpec se veut léger et part de l'existant.
   - BMAD v6.12 laisse l'étape de construction décider du niveau de cérémonie.

   [speckit-issues, boeckeler-2025-sdd, openspec, bmad — D]
6. **Les rôles se compriment au profit des points de contrôle.** Le développeur BMAD absorbe la planification de sprint ; Superpowers se passe de personas. La valeur se déplace vers le TDD, la revue et la vérification, ce qui converge avec [A1](a1-coordination.md). [bmad, superpowers — D]
7. **La capitalisation entre projets émerge** :
   - l'étape « compound » de Compound Engineering, où chaque travail doit faciliter le suivant ;
   - `AGENTS.md` enrichi à chaque itération (boucle Ralph) ;
   - playbooks mis à jour par petites modifications (ACE).

   Mais un fichier d'instructions généré sans curation dégrade les résultats ([A2](a2-contexte-evolutif.md)) : la capitalisation doit passer par un humain. [compound-engineering, ralph, zhang-2026-ace, gloaguen-2026-agentsmd — A/B/D]
8. **Rien n'a été évalué.**
   - Aucune évaluation indépendante ne compare un module, un preset ou un profil au socle seul.
   - Aucune méthode ne vise les spécificités d'agence : plusieurs clients, confidentialité, livrables non-code (maquettes, contenus, recette).
   - Plusieurs méthodes sont instables : GSD archivé puis déplacé, Roo Code fermé, Vibe Kanban en arrêt.

   [outils, §2 — D]

## Implications

- **Socle** : le [modèle v0](../2-poc/modele-v0.md) — connaissance projet, protocoles, adaptateurs sur fichiers standard.
- **Pack de typologie** : un dossier de connaissances (glossaire type, checklists, hiérarchie des sources par défaut, rôles, critères d'acceptation types) et un niveau de cérémonie. Pas de workflow propre (hypothèse H6).
- **Deux chemins de cérémonie** : un chemin court (proposition, tâches, implémentation testée, revue) et un chemin complet (brief, spec, architecture, lots), avec une règle de bascule explicite.
- **Capitalisation** : à chaque fin de projet, proposer des ajouts au pack, validés par un humain.

## Pour le POC

- **Mesurer la valeur marginale d'un pack** : même tâche avec et sans pack, à coût égal.
- **Mesurer la part de la mise en place** qui modifie la connaissance, et celle qui modifie le workflow (H6).
- **Question ouverte :** quelles typologies retenir pour l'agence, et comment les décomposer selon les quatre axes ?
