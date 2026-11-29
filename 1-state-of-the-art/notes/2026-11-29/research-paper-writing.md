# Research paper writing skill review

2026-11-29. Applied version 1.1.0 of the [Hermes optional skill](https://github.com/NousResearch/hermes-agent/tree/bf0203a794a07aac3ff764972ab9087baa4e4f4e/optional-skills/research/research-paper-writing) to the [Sentinel framing manuscript](../../../paper/framing/sentinel-framing-icml2027.tex). This was an editorial use of the skill. It produced no experimental observations about agent performance.

## Installation and inputs

The Codex skill installer fetched commit `bf0203a794a07aac3ff764972ab9087baa4e4f4e` to a disposable directory under `sandbox/`. The installed files matched the inspected upstream checkout. The bundle contains instructions, reference documents, conference templates and an example Makefile. The writing pass used the main instructions and the drafting, writing and reviewer guides. Three readers independently examined the manuscript for evidence, methodology and clarity. The evidence reader checked the four cited scholarly works. No bundled Makefile, plugin, MCP server or optional Python dependency was needed.

To repeat the installation from the repository root:

```sh
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo NousResearch/hermes-agent --ref bf0203a794a07aac3ff764972ab9087baa4e4f4e \
  --path optional-skills/research/research-paper-writing --dest sandbox/skills
```

## Review findings

- **Unit of evaluation.** Planners can create different numbers of subtasks for the same goal. The revised comparison fixes the owner's deliverables and acceptance criteria before planning. It charges time and cost through integration.
- **Owner attention.** Scripted questions can reveal repeated requests or missed escalations. Estimating their burden in human minutes needs observations from people.
- **Scope of evidence.** The manuscript now names the datasets and comparator for the instruction-file costs. It treats same-vendor model and harness pairing as a Sentinel design choice. [Gloaguen et al., §4.2](https://arxiv.org/html/2602.11988v3#S4.SS2) · [Xu et al., §3.1](https://arxiv.org/html/2610.14224v1#S3.SS1)
- **Open decision.** The proposed sequence allows the literature review to answer RQ1. The current POC exit criterion calls for a main-testbed comparison for every core question. The paper flags this decision for owner review.

## Verification

Rebuilt the six-page framing and three-page memory papers with Tectonic 0.17.0. The ICML style host failed DNS resolution, so the build used ICML 2027 style files with matching Git blob IDs in two public template mirrors. Before revising the manuscript, the build reproduced the prior framing PDF's layout-preserving text extraction exactly. Verified the new PDFs' embedded reference links and the memory paper's ten bibliography entries. Visual inspection confirmed the corrected project correspondence line in the memory paper. Removed the temporary installation after the review.
