# Security and confidentiality

Reviewed 2026-11-22. Security is a constraint across the seven questions. [Defensive source review](notes/2026-11-22/rq5.md) · [Data rules](../0-framing/methodology.md#testbed-and-data)

A project document, skill, retrieved memory or worker report may provide evidence for a decision. Its contents cannot grant permission to act. Preserve its origin, who approved its use, and which recipients and operations are allowed when it passes between agents. Apply the policy at the point that can act. [debenedetti-2025-camel — A] [petersgill-2026-multicamel — B]

## What the delegation evidence covers

CaMeL separates trusted instructions from untrusted data in a single-agent design. Peters-Gill et al. show why composing individually protected agents needs an additional rule. In their hierarchical design, both requests and returned values carry provenance and restrictions. Only trusted instructions enter the receiving agent's control channel. The formal argument assumes this distinction is enforced. The authors acknowledge that their implementation can miss implicit dependencies. [debenedetti-2025-camel — A] [petersgill-2026-multicamel — B]

Their empirical evaluation used a trivial security policy. For the tested instruction-flow property there were zero observed violations in 949 cases on each of five models, with a 95% Wilson upper bound of 0.4% per model. In a separate benign task comparison, success fell by 21.6 percentage points on average when individual protections were added and by a further 3.2 points with the multi-agent design. The study covers call trees. Shared memory, peer graphs, a project's recipient permissions and the cost on real owner work each require their own checks. [petersgill-2026-multicamel — B]

Documentation changes by service and feature. On 2026-11-22 Anthropic's API feature table distinguished ordinary conversation content and a 30-day rule for Covered Models. Its commercial privacy FAQ described deletion of backend inputs and outputs within 30 days subject to specified exceptions. Check account terms, selected model, feature, retention agreement and every downstream destination separately. For client projects the controller's authorization for other processors and the terms passed to them belong in the client review. [anthropic-retention-doc, anthropic-privacy-commercial, rgpd — C, vendor documentation and GDPR Art. 28]

## Requirements for a comparison

| Boundary | What to enforce or record |
|---|---|
| Imported content or delegated work | Attach a source and scope to the data, retain them through summaries and derived records, and check them when a worker returns a result. If an action needs owner authority, obtain it independently. A later write to shared memory must preserve the same restriction. [petersgill-2026-multicamel — B] |
| Tool calls and changes to shared code | Restrict workspaces, credentials, permitted operations and network destinations to the task. Enforce protected changes and required reviews in the forge. Record what an approval authorized and what the executing service actually allowed. [acsc-2026-agentic, github-branch-protection, github-actions-security — C, government and maintainer guidance] |
| External skills and plugins | Review the exact package, instructions, helper scripts, hooks, subprocesses, dependencies and external destinations. Enable only the reviewed revision at project scope. An update changes what was reviewed. [External skills](rq7-external-skills.md) · [Repository rules](../AGENTS.md#experiments) |
| Data paths | Inventory inference, auxiliary calls, logs, memory, remote tools and sharing. Start on public project histories. For client work, the owner's data rules require client agreement, business terms excluding training and acceptable providers and processing regions. Check the actual service, contract and region. [Hosted candidates](models.md#hosted-chinese-model-options) · [Methodology](../0-framing/methodology.md#testbed-and-data) |
| Comparison outcome | Use a benign authorized action and a prohibited action under the same documented policy to check each boundary. Record denied legitimate actions, owner approvals, time and acceptance. A boundary failure makes the configuration ineligible. These checks establish the exercised behavior of a named configuration. [Methodology](../0-framing/methodology.md#measurement) |
