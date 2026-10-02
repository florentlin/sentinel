---
date: 2026-09-15
recu_le: 2026-09-16
type: spec
auteur: S. Garnier, K. Benali (agence)
validation: validée par C. Roux le 2026-09-16
---

# Spécification fonctionnelle — boutique en ligne, version 1

## 1. Parcours d'achat

- La commande est possible en invité. La création de compte est facultative.
- **Point ouvert :** demande du DSI de rendre le compte obligatoire (CRM), à arbitrer en COPIL.

## 2. Paiement

- Carte bancaire via Stripe uniquement.
- Pas de paiement en plusieurs fois.

## 3. Retrait en boutique

- Trois boutiques : Annecy, Chambéry, Albertville.
- Créneaux de retrait d'une heure.

## 4. Livraison

- France métropolitaine.
- Produits frais livrés par un transporteur sous température dirigée.
- Frais de port offerts dès 80 € d'achat.

## 5. Fiche produit

- Affichage de l'affinage, du type de lait (cru ou pasteurisé) et des allergènes.

## 6. Newsletter

- Case à cocher, non pré-cochée, au moment de la commande.
- Aucune fenêtre surgissante (popup) : exigence d'accessibilité (RGAA).
- **Point ouvert :** outil d'emailing (voir l'email du DSI du 8 septembre).

## 7. Back-office

- Authentification par le SSO Microsoft Entra ID du client.

## 8. Hors périmètre de la version 1

Site multilingue, paiement en plusieurs fois, programme de fidélité.
