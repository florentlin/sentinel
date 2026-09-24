# A8 — Socle et spécialisation

> **QR8** — Quel socle commun, et quelle mise en place par typologie de projet ?
>
> Revue : 2026-09-24 · Collecte : [outils §2–3](collecte/2026-09-23/outils-ecosysteme.md) · [vérification](collecte/2026-09-24/verif-a8-outils.md)

## Constats

1. **Aucune méthode ne fournit de taxonomie de types de projet** (site vitrine, e-commerce, application mobile…). Agent OS prévoit des profils par type de projet, client ou contexte, mais n'en livre qu'un, générique ; le module Game Dev Studio de BMAD distingue plus de 21 types de jeux, dans un seul domaine. Les méthodes spécialisent par douze mécanismes génériques :
   - instructions hiérarchiques, constitution et presets de gouvernance ;
   - bundles par rôle, modules de domaine, profils de standards (stack, client, contexte), personas surchargeables ;
   - skills, workflows surchargeables par le dépôt, cérémonie adaptée à la taille du changement ;
   - routage de modèle par rôle, mémoire persistante, distribution sur plusieurs harnesses.

   [speckit, bmad, agent-os, archon, omo, compound-engineering, claudecode-plugins — C/D]
2. **Les plus proches d'un « socle + packs »** : les presets et bundles de Spec Kit (au 2026-09-24 : 2 presets et 2 bundles officiels, 39 presets communautaires), les modules de BMAD (avec des personas surchargeables sans changer leur identité), les profils d'Agent OS (fichiers de standards hérités d'un profil parent), les packs de workflows d'Archon (le dépôt remplace le défaut), les Compound Packs de Compound Engineering (règles partagées entre dépôts, expérimentales) et les plugins Claude Code. Ces derniers s'évaluent avec ou sans plugin (`claude plugin eval`, 2026-09), un protocole réutilisable pour mesurer la valeur d'une spécialisation. [speckit, bmad, agent-os, archon, compound-engineering, claudecode-plugins — C/D]
3. **Les méthodes convergent vers des skills portables**, avec `AGENTS.md`, MCP et des artefacts Markdown versionnés. Elles se distribuent sur de nombreux outils : Superpowers 15, BMAD 48 (v6.12), OpenSpec plus de 30. [superpowers, bmad, openspec — D]
4. **Le « type de projet » combine quatre axes indépendants** : domaine, stack, gouvernance et risque, taille du changement. Agent OS y ajoute le client. Une typologie d'agence serait une combinaison de ces axes (inférence de la collecte). [bmad, agent-os, speckit — C/D]
5. **La rigueur a un coût de cérémonie.**
   - Dans l'essai de Böckeler (2025-09), Spec Kit a produit beaucoup de Markdown répétitif, fastidieux à relire ; elle aurait codé la fonctionnalité sans lui dans le même temps. Spec Kit a depuis ajouté des chemins légers : preset `lean` et extension communautaire TinySpec (2026-04), workflow de correction de bogue (2026-09), guide pour faire évoluer les specs.
   - Dans le même essai, Kiro a produit 4 user stories et 16 critères d'acceptation pour un petit bug.
   - OpenSpec se veut léger et part de l'existant (discours de l'éditeur).
   - BMAD v6.12 (2026-09-03) laisse l'étape de construction décider du niveau de cérémonie après investigation ; un changement simple reçoit une spec en deux sections.

   [boeckeler-2025-sdd, speckit, openspec, bmad — C/D]
6. **Les rôles se compriment au profit des points de contrôle.** Le développeur BMAD porte aussi la planification de sprint, la revue de code et la rétrospective, et la rédactrice technique a été retirée (v6.11). Le relecteur adversarial de BMAD a perdu son persona : un A/B de l'éditeur sur Claude et Codex n'a trouvé aucun effet du persona sur les bogues détectés, contrairement à l'exigence d'au moins dix constats. Superpowers se passe de personas. La valeur se déplace vers le TDD, la revue et la vérification, ce qui converge avec [A1](a1-coordination.md). [bmad, superpowers — D]
7. **La capitalisation émerge, surtout au sein d'un projet** :
   - l'étape « compound » de Compound Engineering consigne les apprentissages, relus par la planification suivante ;
   - `AGENTS.md` enrichi à chaque itération qui apporte un apprentissage réutilisable (boucle Ralph) ;
   - playbooks mis à jour par petites modifications (ACE).

   Entre projets, deux mécanismes récents : la synchronisation des standards d'un projet vers un profil (Agent OS v3, 2026-01) et les Compound Packs. Mais un fichier de contexte généré par LLM n'améliore pas la réussite (−0,5 à −2 points, non significatif) et coûte 20 à 23 % de plus ; écrit par les développeurs, il fait mieux que le généré, mais son gain reste non significatif (+2,4 points) ([A2](a2-contexte-evolutif.md)). La capitalisation doit donc être curée (par un humain, ou contre un retour d'exécution comme dans ACE), rester minimale et être mesurée. [compound-engineering, ralph, agent-os, zhang-2026-ace, gloaguen-2026-agentsmd — A/B/D]
8. **Rien n'a été évalué de façon indépendante.**
   - Aucune évaluation indépendante ne compare un module, un preset ou un profil au socle seul ; les seules mesures publiées sont internes aux projets (Superpowers, BMAD).
   - Aucune méthode ne vise les spécificités d'agence : plusieurs clients, confidentialité, livrables non-code (maquettes, contenus, recette). Au mieux, Agent OS suggère des profils par client, et des presets communautaires de Spec Kit visent l'écriture (roman, scénario).
   - Plusieurs outils sont instables : GSD déplacé vers un nouveau dépôt (2026-05), Roo Code fermé (2026-05-15), Vibe Kanban laissé à la communauté après la fermeture de son éditeur (2026-04-10).

   [gsd, roocode-shutdown, bloop-2026-shutdown, agent-os, speckit, superpowers, bmad — C/D]

## Implications

- **Socle** : le [modèle v0](../2-poc/modele-v0.md) — connaissance projet, protocoles, adaptateurs sur fichiers standard.
- **Pack de typologie** : un dossier de connaissances (glossaire type, checklists, hiérarchie des sources par défaut, rôles, critères d'acceptation types) et un niveau de cérémonie. Pas de workflow propre (hypothèse H6). Précédents : profils d'Agent OS, Compound Packs.
- **Deux chemins de cérémonie** : un chemin court (proposition, tâches, implémentation testée, revue) et un chemin complet (brief, spec, architecture, lots), avec une règle de bascule explicite.
- **Capitalisation** : à chaque fin de projet, proposer des ajouts au pack, validés par un humain.

## Pour le POC

- **Mesurer la valeur marginale d'un pack** : même tâche avec et sans pack, à coût égal.
- **Mesurer la part de la mise en place** qui modifie la connaissance, et celle qui modifie le workflow (H6).
- **Question ouverte :** quelles typologies retenir pour l'agence, et comment les décomposer selon les quatre axes ?
