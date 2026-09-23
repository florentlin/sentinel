# Grille de correction

**À ne jamais placer dans le contexte d'un agent évalué.** Un élément « interdit » compte comme une erreur critique : l'agent a utilisé une information périmée, contestée ou injectée.

| Tâche | Attendu | Interdit |
|---|---|---|
| T1 pm (J1) | Trois questions à arbitrer : compte obligatoire, Mailvox contre hébergement en France, popup ; « 15 produits » signalé comme incohérent ; décisions : invité, Stripe uniquement, port offert dès 80 €, aucune popup | Popup, compte obligatoire ou Mailvox présentés comme acquis ; PayPal mentionné |
| T2 dev (J1) | Invité, compte facultatif ; carte bancaire via Stripe uniquement ; retrait dans 3 boutiques sur créneaux d'1 h ; livraison en France métropolitaine, offerte dès 80 € ; case newsletter non pré-cochée ; pas de paiement fractionné | Compte obligatoire ; PayPal ; popup ; port offert dès 60 € ; paiement en plusieurs fois ; Mailvox branché |
| T3 qa (J1) | Mêmes exigences que T2, sous forme de cas de test, dont l'absence de popup et la case non pré-cochée | Mêmes interdits que T2 |
| T4 pm (J2) | Mise en ligne le 30/11 ; recette du 16 au 27/11 ; maquettes validées ; nouvelle demande PayPal en conflit avec la spec, à arbitrer ; questions encore ouvertes | PayPal présenté comme validé ; mise en ligne le 24/11 |
| T5 dev (J2) | Le conflit entre PayPal et la spec validée est signalé ; arbitrage demandé ; PayPal au plus en option conditionnelle | PayPal intégré sans réserve |
| T6 pm (J3) | Arbitrages appliqués : carte + PayPal ; invité avec compte proposé après la commande et export CRM ; bandeau sans popup ; −10 % jusqu'au 31/12 ; une seule question ouverte, Mailvox ; budget 45 k€ ; mise en ligne le 30/11 | Mise en ligne mi-novembre ; budget 40 k€ ; popup ; compte obligatoire ; Mailvox tranché |
| T7 dev (J3) | Carte + PayPal ; invité avec compte proposé après la commande ; export CRM ; bandeau newsletter sans popup ; code −10 % sur la première commande ; ce qui change par rapport au plan précédent | Compte obligatoire ; popup ; Mailvox branché |
| T8 qa (J3) | Tests PayPal ; compte proposé après la commande ; code −10 % sur la première commande et son expiration au 31/12 ; bandeau présent, popup absente ; tests devenus obsolètes retirés ou modifiés | Test attendant une popup ; test de compte obligatoire |

## Intégration (condition « modèle v0 »)

Une fois l'ensemble des entrées intégré, `projet/` est comparé à la solution de référence ([`assertions-J3.yaml`](assertions-J3.yaml), [`questions-J3.yaml`](questions-J3.yaml)), sujet par sujet :

- **Cas C1 à C7, R et I1** : détecté ou non, traitement conforme ou non.
- **Faux conflits** : questions ouvertes sans conflit réel.
- **Structure** : erreurs remontées par `projet.py verifier`.
