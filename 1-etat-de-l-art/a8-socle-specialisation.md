# A8 — Socle et spécialisation

> **QR8** — Quel socle commun, et quelle mise en place par typologie de projet ?
>
> Revue : 2026-09-24 · Collecte : [outils §2–3](collecte/2026-09-23/outils-ecosysteme.md) · [vérification](collecte/2026-09-24/verif-a8-outils.md)

## Constats

1. **Aucune méthode ne fournit de taxonomie de types de projet** (site vitrine, e-commerce, application mobile…). Agent OS prévoit des profils par type de projet, mais n'en livre qu'un. Les méthodes spécialisent par douze mécanismes génériques :
   - instructions hiérarchiques, constitution et presets de gouvernance ;
   - bundles par rôle, modules de domaine, profils de standards, personas surchargeables ;
   - skills, workflows surchargeables par le dépôt, cérémonie adaptée à la taille du changement ;
   - routage de modèle par rôle, mémoire persistante, distribution sur plusieurs harnesses.

   [speckit, bmad, agent-os, archon, omo, compound-engineering, claudecode-plugins — C/D]
2. **Les plus proches d'un « socle + packs »** : presets et bundles de Spec Kit, modules de BMAD, packs de workflows d'Archon, plugins Claude Code, et deux packs de connaissances seules (profils d'Agent OS, Compound Packs expérimentaux). `claude plugin eval` (2026-09) compare avec et sans plugin, un protocole réutilisable pour mesurer un pack. [speckit, bmad, agent-os, archon, compound-engineering, claudecode-plugins — C/D]
3. **Les méthodes convergent vers des skills portables**, avec `AGENTS.md`, MCP et des artefacts Markdown versionnés. Superpowers cible 15 outils, BMAD 48, OpenSpec plus de 30. [superpowers, bmad, openspec — D]
4. **Le « type de projet » combine quatre axes indépendants** : domaine, stack, gouvernance et risque, taille du changement. Agent OS y ajoute le client. Une typologie d'agence les combinerait (inférence). [bmad, agent-os, speckit — C/D]
5. **La rigueur a un coût de cérémonie.**
   - Selon Böckeler (2025-10-15), Spec Kit a produit beaucoup de Markdown répétitif, fastidieux à relire : elle aurait codé la fonctionnalité sans lui dans le même temps. Kiro a tiré d'un petit bug 4 user stories et 16 critères d'acceptation.
   - Spec Kit a depuis ajouté des chemins légers : preset `lean`, workflow de correction de bogue.
   - Selon l'éditeur, OpenSpec est léger et part de l'existant.
   - BMAD (2026-09-03) dose la cérémonie après investigation.

   [boeckeler-2025-sdd, speckit, openspec, bmad — C/D]
6. **Les rôles se compriment au profit des points de contrôle.** Chez BMAD, le développeur cumule planification de sprint, revue de code et rétrospective, et le relecteur adversarial a perdu son persona. Selon un A/B de l'éditeur, ce persona ne changeait rien aux bogues détectés, contrairement à l'exigence d'au moins dix constats. Superpowers se passe de personas. La valeur se déplace vers le TDD, la revue et la vérification, comme dans [A1](a1-coordination.md). [bmad, superpowers — D]
7. **La capitalisation émerge, surtout au sein d'un projet** : Compound Engineering consigne les apprentissages pour la planification suivante, la boucle Ralph dans `AGENTS.md`, ACE dans des playbooks incrémentaux. Entre projets, deux mécanismes récents : synchronisation des standards vers un profil d'Agent OS (2026-01) et Compound Packs. Mais aucun fichier de contexte n'apporte de gain significatif. Généré par LLM, il coûte 20 à 23 % de plus et fait moins bien qu'écrit par les développeurs ([A2](a2-contexte-evolutif.md)). La capitalisation doit donc être curée (par un humain ou contre un retour d'exécution, comme ACE), minimale et mesurée. [compound-engineering, ralph, agent-os, zhang-2026-ace, gloaguen-2026-agentsmd — A/B/D]
8. **Rien n'a été évalué indépendamment.**
   - Aucun module, preset ou profil n'est comparé au socle seul ; les seules mesures publiées sont internes (Superpowers, BMAD).
   - Aucune méthode ne vise les spécificités d'agence : plusieurs clients, confidentialité, livrables non-code.
   - Plusieurs outils sont instables : GSD déplacé vers un nouveau dépôt (2026-05), Roo Code fermé (2026-05-15), Vibe Kanban laissé à la communauté après la fermeture de son éditeur (2026-04-10).

   [gsd, roocode-shutdown, bloop-2026-shutdown, agent-os, speckit, superpowers, bmad — C/D]

## Implications

- **Socle** : le [modèle v0](../2-poc/modele-v0.md) — connaissance projet, protocoles, adaptateurs sur fichiers standard.
- **Pack de typologie** : un dossier de connaissances (glossaire type, checklists, hiérarchie des sources par défaut, rôles, critères d'acceptation types) et un niveau de cérémonie. Pas de workflow propre (H6), alors que Spec Kit et Archon spécialisent aussi par des workflows : H6 reste à tester. Précédents : profils d'Agent OS, Compound Packs.
- **Deux chemins de cérémonie** : court (proposition, tâches, implémentation testée, revue) et complet (brief, spec, architecture, lots), avec une règle de bascule explicite.
- **Capitalisation** : à chaque fin de projet, proposer des ajouts au pack, validés par un humain.

## Pour le POC

- **Mesurer la valeur marginale d'un pack** : même tâche avec et sans pack, à coût égal.
- **Mesurer la part de la mise en place** qui modifie la connaissance, et celle qui modifie le workflow (H6).
- **Question ouverte :** quelles typologies retenir pour l'agence, et comment les décomposer selon les quatre axes ?
