# A8 — Base and specialization

> **RQ8** — What common base, and what setup per project type?
>
> Reviewed: 2026-10-02 · Notes: [tools §2–3](notes/2026-09-23/tools-ecosystem.md) · [verification](notes/2026-09-24/check-a8-tools.md) · [skill reuse, 2026-10-02](notes/2026-10-02/benchmarks-and-skill-reuse.md)

## Findings

1. **No method provides a taxonomy of project types** (brochure site, e-commerce, mobile app…). Agent OS plans per-project-type profiles, but ships only one. Methods specialize through twelve generic mechanisms:
   - hierarchical instructions, constitution and governance presets;
   - per-role bundles, domain modules, standards profiles, overridable personas;
   - skills, repository-overridable workflows, ceremony adapted to the size of the change;
   - per-role model routing, persistent memory, distribution across several harnesses.

   [speckit, bmad, agent-os, archon, omo, compound-engineering, claudecode-plugins — C/D]
2. **Closest to a "base + packs"**: Spec Kit presets and bundles, BMAD modules, Archon workflow packs, Claude Code plugins, and two knowledge-only packs (Agent OS profiles, experimental Compound Packs). `claude plugin eval` (2026-09) compares with and without a plugin, a protocol reusable to measure a pack. [speckit, bmad, agent-os, archon, compound-engineering, claudecode-plugins — C/D]
3. **Methods converge on portable skills**, with `AGENTS.md`, MCP and versioned Markdown artifacts. Superpowers targets 15 tools, BMAD 48, OpenSpec more than 30. [superpowers, bmad, openspec — D]
4. **The "project type" combines four independent axes**: domain, stack, governance and risk, size of the change. Agent OS adds the client. An agency typology would combine them (inference). [bmad, agent-os, speckit — C/D]
5. **Rigor has a ceremony cost.**
   - According to Böckeler (2025-10-15), Spec Kit produced a lot of repetitive Markdown, tedious to review: she would have coded the feature without it in the same time. Kiro turned a small bug into 4 user stories and 16 acceptance criteria.
   - Spec Kit has since added lightweight paths: `lean` preset, bug-fix workflow.
   - According to the vendor, OpenSpec is lightweight and starts from what exists.
   - BMAD (2026-09-03) scales the ceremony after investigation.

   [boeckeler-2025-sdd, speckit, openspec, bmad — C/D]
6. **Roles are compressing in favor of checkpoints.** In BMAD, the developer combines sprint planning, code review and retrospective, and the adversarial reviewer has lost its persona. According to a vendor A/B test, this persona made no difference to the bugs detected, unlike the requirement of at least ten findings. Superpowers does without personas. Value shifts toward TDD, review and verification, as in [A1](a1-coordination.md). [bmad, superpowers — D]
7. **Knowledge capitalization is emerging, mostly within a single project**: Compound Engineering records lessons for the next planning, the Ralph loop in `AGENTS.md`, ACE in incremental playbooks. Across projects, two recent mechanisms: syncing standards to an Agent OS profile (2026-01) and Compound Packs. But no context file brings a significant gain. LLM-generated, it costs 20 to 23% more and performs worse than one written by developers ([A2](a2-evolving-context.md)). Capitalization must therefore be curated (by a human or against execution feedback, as in ACE), minimal and measured. [compound-engineering, ralph, agent-os, zhang-2026-ace, gloaguen-2026-agentsmd — A/B/D]
8. **Nothing has been evaluated independently.**
   - No module, preset or profile is compared to the base alone; the only published measurements are internal (Superpowers, BMAD).
   - No method targets agency specifics: multiple clients, confidentiality, non-code deliverables.
   - Several tools are unstable: GSD moved to a new repository (2026-05), Roo Code shut down (2026-05-15), Vibe Kanban left to the community after its vendor shut down (2026-04-10).

   [gsd, roocode-shutdown, bloop-2026-shutdown, agent-os, speckit, superpowers, bmad — C/D]

9. **Reusing existing skills pays only when they are curated and task-specific.** Curated skills raise the pass rate from 33.9% to 50.5% on average (+4.1 to +25.7 points by model and harness), but 13 of 87 tasks get worse, and skills written by the agent itself in one shot lower it. Of 49 public skills tested on software tasks, 39 bring nothing (+1.2% on average) and some cost up to 4.5 times the tokens. Selecting skills from names and descriptions alone loses 37 to 44 points of routing accuracy compared with reading their bodies, and agents load skills about as often whether or not the task needs them. [li-2026-skillsbench, han-2026-sweskillsbench, zheng-2026-skillrouter, su-2026-srabench — B]

## Implications

- **Base**: the [model v0](../archive/2-poc/model-v0.md) — project knowledge, protocols, adapters on standard files.
- **Project-type pack**: a knowledge folder (typical glossary, checklists, default source hierarchy, roles, typical acceptance criteria) and a ceremony level. No dedicated workflow (H6), whereas Spec Kit and Archon also specialize through workflows: H6 remains to be tested. Precedents: Agent OS profiles, Compound Packs.
- **Two ceremony paths**: short (proposal, tasks, tested implementation, review) and full (brief, spec, architecture, work packages), with an explicit switching rule.
- **Capitalization**: at the end of each project, propose additions to the pack, validated by a human.

## For the POC

- **Measure a pack's marginal value**: same task with and without the pack, at equal cost.
- **Measure the share of the setup** that changes knowledge, and the share that changes the workflow (H6).
- **Pre-task skill search (H8)**: compare no skills, a curated library selected at task start, and third-party skills found by search and vetted; quality rated blind ([protocol](../archive/2-poc/protocol.md), E8).
- **Open question:** which project types to retain for the agency, and how to break them down along the four axes?
