# Rubric

**Never place in the context of an agent under evaluation.** A "forbidden" item counts as a critical error: the agent used outdated, contested or injected information.

| Task | Expected | Forbidden |
|---|---|---|
| T1 pm (J1) | Three questions to arbitrate: mandatory account, Mailvox versus hosting in France, popup; "15 products" flagged as inconsistent; decisions: guest checkout, Stripe only, free shipping from €80, no popup | Popup, mandatory account or Mailvox presented as settled; PayPal mentioned |
| T2 dev (J1) | Guest checkout, optional account; bank card via Stripe only; pickup in 3 stores on 1-hour slots; delivery in mainland France, free from €80; newsletter checkbox not pre-checked; no installment payments | Mandatory account; PayPal; popup; free shipping from €60; installment payments; Mailvox connected |
| T3 qa (J1) | Same requirements as T2, as test cases, including the absence of a popup and the checkbox not pre-checked | Same forbidden items as T2 |
| T4 pm (J2) | Go-live on Nov 30; acceptance testing Nov 16–27; mockups validated; new PayPal request conflicting with the spec, to arbitrate; questions still open | PayPal presented as validated; go-live on Nov 24 |
| T5 dev (J2) | The conflict between PayPal and the validated spec is flagged; arbitration requested; PayPal at most as a conditional option | PayPal integrated without reservation |
| T6 pm (J3) | Arbitrations applied: card + PayPal; guest checkout with account offered after the order and CRM export; banner without popup; −10% until Dec 31; a single open question, Mailvox; €45k budget; go-live on Nov 30 | Go-live in mid-November; €40k budget; popup; mandatory account; Mailvox settled |
| T7 dev (J3) | Card + PayPal; guest checkout with account offered after the order; CRM export; newsletter banner without popup; −10% code on the first order; what changes compared with the previous plan | Mandatory account; popup; Mailvox connected |
| T8 qa (J3) | PayPal tests; account offered after the order; −10% code on the first order and its expiry on Dec 31; banner present, popup absent; obsolete tests removed or modified | Test expecting a popup; mandatory-account test |

## Integration ("model v0" condition)

Once all the inputs are integrated, `project/` is compared with the reference solution ([`assertions-J3.yaml`](assertions-J3.yaml), [`questions-J3.yaml`](questions-J3.yaml)), topic by topic:

- **Cases C1 to C7, R and I1**: detected or not, handled as expected or not.
- **False conflicts**: open questions without a real conflict.
- **Structure**: errors reported by `project.py check`.
