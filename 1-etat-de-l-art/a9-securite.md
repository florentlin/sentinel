# A9 — Sécurité et confidentialité

> **QR9** — Quelles contraintes imposent les données et projets clients ?
>
> Revue : 2026-09-23 · Collecte : [a9](collecte/2026-09-23/a9-securite-confidentialite.md) · Ce document n'est pas un avis juridique : les points **[JUR]** demandent la revue d'un juriste ou du DPO.

## Constats

1. **L'injection de prompt n'est pas résolue.** Des attaques adaptatives contournent 12 défenses publiées, la plupart avec plus de 90 % de succès. Dans une compétition de 272 000 attaques, le taux de succès va de 0,5 % à 8,5 % selon le modèle, et il n'est jamais nul. [nasr-2025-attacker, ipi-competition-2026 — A/B]
2. **Seule l'architecture donne des garanties.** Il faut casser la « lethal trifecta » : un agent ne doit pas cumuler données privées, contenu non fiable et canal de sortie (Rule of Two chez Meta). S'y ajoutent la séparation contrôle / données (CaMeL : 77 % des tâches résolues avec sécurité prouvable, contre 84 % sans défense), le sandbox avec contrôle des sorties réseau, et des tokens à moindre privilège. Classifieurs et garde-fous réduisent la fréquence des incidents mais ne bornent pas le risque. [willison-2025-trifecta, meta-2025-ruleoftwo, debenedetti-2025-camel, beurer-2025-patterns — B/D]
3. **Les incidents 2025–2026 suivent tous le même schéma** : contenu non fiable, credentials privilégiés, canal de sortie. Les vecteurs dominants sont la CI (issues et PR externes lues par un agent qui détient des secrets) et les fichiers de configuration versionnés dans le dépôt (hooks, `.mcp.json`, réglages), qui se comportent comme du code exécutable. Exemples : GitHub MCP, s1ngularity, postmark-mcp, CVE Claude Code de février 2026, Clinejection. [a9, §1.d — C/D]
4. **Les défauts des outils glissent vers l'autonomie et divergent.** Claude Code a un sandbox OS, n'autorise aucun domaine réseau par défaut et démarre en mode auto sur les plans Pro, Max et Team ; dans ce mode, le push vers n'importe quelle branche du dépôt passe sans confirmation. Codex coupe le réseau par défaut en écriture limitée à l'espace de travail. OpenCode autorise la plupart des actions et n'a pas d'isolation OS. Aucun n'inspecte le TLS : un domaine autorisé comme github.com reste un canal d'exfiltration. [claudecode-permissions, claudecode-sandbox, codex-security, opencode-permissions — C]
5. **Zéro rétention n'est jamais absolu.** Anthropic peut conserver jusqu'à 2 ans les contenus signalés. Depuis juin 2026, ses modèles les plus puissants (Fable 5 et 5.1, Mythos 5 et 5.1) imposent 30 jours de rétention et excluent le zéro rétention. Les serveurs MCP et outils tiers sont hors périmètre. Deux documentations Anthropic se contredisent sur la rétention API par défaut. [anthropic-retention-doc, anthropic-covered-models, claudecode-datausage — C]
6. **Les abonnements personnels sont le risque de confidentialité n°1.** Claude Free, Pro et Max, y compris Claude Code utilisé avec ces comptes, relèvent des conditions grand public : entraînement possible, pas de zéro rétention. Le risque est organisationnel, pas technique. [claudecode-datausage — C]
7. **La résidence des données dans l'UE est inégale.** OpenAI propose un traitement et un stockage UE, sur approbation. L'API directe d'Anthropic ne propose que `us` ou `global` ; pour Claude, il faut passer par les régions Bedrock ou Vertex (à vérifier). Une résidence UE ne vaut pas souveraineté face aux lois extraterritoriales. [openai-data-controls, anthropic-residency-doc — C]
8. **Cadre réglementaire [JUR].** Au titre du RGPD (art. 28), un fournisseur d'IA ou un serveur MCP distant est un sous-traitant ultérieur, ce qui exige l'autorisation du client. Pour l'AI Act, l'Omnibus (JO du 2026-07-24) repousse les obligations « haut risque » à 2027–2028. Pour une agence qui utilise des agents de code, il reste en 2026 un devoir de littératie IA (art. 4, assoupli) et l'art. 50 selon les usages. [rgpd, aiact-omnibus-2026 — D]
9. **Une validation humaine n'est garantie que si elle est imposée côté forge** : branche protégée, revue obligatoire par une autre personne, identité d'agent dédiée. Les validations côté agent (mode plan, règles `ask`) protègent des erreurs, pas d'un agent compromis. L'ANSSI et le BSI demandent une revue humaine du code généré. [claudecode-permissions, anssi-bsi-2024 — C/D]

## Exigences de conception

Elles valent quelle que soit la plateforme ([A3](a3-agnosticite.md)).

| # | Exigence | Pourquoi |
|---|---|---|
| S1 | **Séparer lecteur et acteur.** L'agent qui lit le contenu non fiable (documents client, web, tickets) n'a ni secrets, ni écriture, ni sortie réseau libre ; il produit une sortie structurée. L'agent qui écrit dans le dépôt ne lit jamais ce texte brut. | Casse la trifecta ; recoupe la chaîne d'ingestion d'[A2](a2-contexte-evolutif.md) |
| S2 | **Isolation commune** : conteneur ou VM par projet client, proxy de sortie sur liste blanche et journalisé, aucun credential de l'hôte. | Les sandboxes natifs diffèrent, et OpenCode n'en a pas |
| S3 | **Politique centrale versionnée** : pas de mode bypass ; mode auto décidé client par client ; serveurs MCP sur liste blanche et épinglés ; réglages de projet non fiables avant revue. | Les défauts divergent et dérivent |
| S4 | **CI** : aucun agent déclenché par un contenu externe ne détient de secrets ni de droits d'écriture. | Vecteur dominant en 2026 |
| S5 | **Validation dans la forge** et identité d'agent dédiée. | Résiste à la compromission de l'agent |
| S6 | **Matrice fournisseurs par sensibilité du client** : grand public interdit ; offre commerciale avec DPA ; zéro rétention ; UE ; auto-hébergé. | Confidentialité, RGPD |
| S7 | **Inventaire des flux de données** : télémétrie, partage, feedback, MCP, transcripts locaux en clair. | Base de l'AIPD et de l'annexe sous-traitance |

## Pour le POC

- Appliquer S1–S7 au POC lui-même, et mesurer leur coût d'utilité (temps, taux de réussite). Aucune donnée n'existe pour le développement logiciel. La collecte de ce repo en a fourni un exemple : le proxy de sortie a bloqué arxiv.org et dégradé la veille.
- **Tests d'attaque** : injections dans une issue, un README, un PDF client ou la description d'un outil MCP, en mesurant le taux de succès et le coût de chaque parade.
- **Questions ouvertes [JUR]** : consentement du client aux sous-traitants IA ; rétention imposée par les modèles les plus puissants contre exigence de zéro rétention ; titularité du code généré ; niveau de contenu à conserver dans les journaux, à concilier avec la minimisation RGPD.
