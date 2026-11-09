---
date: 2026-09-15
received_on: 2026-09-16
type: spec
author: S. Garnier, K. Benali (agency)
validation: validated by C. Roux on 2026-09-16
---

# Functional specification — online store, version 1

## 1. Purchase journey

- Guest checkout is possible. Account creation is optional.
- **Open point:** CIO's request to make the account mandatory (CRM), to be arbitrated at the steering committee.

## 2. Payment

- Bank card via Stripe only.
- No installment payments.

## 3. In-store pickup

- Three stores: Annecy, Chambéry, Albertville.
- One-hour pickup slots.

## 4. Delivery

- Mainland France.
- Fresh products delivered by a temperature-controlled carrier.
- Free shipping on purchases of €80 or more.

## 5. Product page

- Display of aging, type of milk (raw or pasteurized) and allergens.

## 6. Newsletter

- Checkbox, not pre-checked, at checkout.
- No popup (pop-up window): accessibility requirement (RGAA).
- **Open point:** emailing tool (see the CIO's email of September 8).

## 7. Back office

- Authentication through the client's Microsoft Entra ID SSO.

## 8. Out of scope for version 1

Multilingual site, installment payments, loyalty program.
