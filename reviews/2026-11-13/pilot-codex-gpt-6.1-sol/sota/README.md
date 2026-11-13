# State of the art — cross-cutting synthesis

Evidence cutoff and review date: 2026-11-13. The detailed synthesis is in RQ1.md; citation keys resolve to sources.md.

## Overall conclusion

The strongest practical direction is to make work inspectable and resumable: preserve evidence, expose the current requirement state, and verify material progress. Handoff, requirement-reconstruction, and reporting studies support these mechanisms, but their results do not establish the net benefit of a complete multi-session workflow for one part-time owner. Treat the workflow below as a proposal to test. [handoff, reqmem, progress]

Three distinctions shape the answer. Accurate recall is different from correctly updating requirements and delivering changes. Faster agent activity is different from saving the owner's effort. Adding collaborators is different from improving accepted output after coordination costs. The reviewed evaluations measure different parts of these chains, so their headline percentages cannot be combined into an expected productivity gain. [lme, reqmem, metr25, metr26, scaling]

## Minimal practice suggested by the evidence

The following is a proposed working protocol, not a POC or a validated prescription. Keep it small enough to evaluate against the ordinary one-agent baseline. Its rationale is to reduce rediscovery, state loss, and unsupported completion while making overhead visible. [handoff, reqmem, progress]

| Moment | Proposed practice | Rationale and limit |
| --- | --- | --- |
| Before a work episode | State the goal, current requirements, deliverable, acceptance checks, and owner/agent authority. | Current requirement state and successful implementation need separate checks. [reqmem] |
| At a cold restart | Read a short handoff, inspect linked artifacts, and verify the last relevant state before choosing the next task. | Context-bearing handoffs reduce agent rediscovery in coding experiments; owner-time effects remain untested. [handoff] |
| When information changes | Preserve the source and applicable time; mark what is superseded, what remains valid, and what is unresolved. Review dependent work before proceeding. | Temporal retrieval and conflicting updates require explicit evaluation; provenance-preserving memory is promising. [lme, mab, somem] |
| When splitting work | Assign one bounded output per worker, with sources, dependencies, budget, and integration responsibility. | Multi-agent value depends on separability and coordination cost; vendor research guidance is conditional. [scaling, anthropic-research25] |
| At completion or interruption | Record the artifact, check result, open risks, failed attempts worth preserving, and next action. | Evidence links help distinguish progress claims from verified state; structured notes are not invariably best. [progress, handoff] |
| At a review checkpoint | Check accepted requirements again and compare total owner effort, cost, and quality with the baseline. | Iterative code quality can deteriorate, and perceived productivity can differ from observed outcomes. [slop, metr25] |

For this owner, a candidate state consists of a brief, current requirements/decisions, evidence links, a task list, and one restart note. These may be sections of a few files rather than a new platform. This is a deliberately economical design inference; the evidence does not settle the optimal file layout, refresh frequency, or authority policy. [handoff, somem, reqmem]

## Confidence and evaluation boundary

Confidence is higher in the existence of specific failure modes than in a universal remedy. Original studies document rediscovery, stale or omitted requirements, unsupported completion, and task-dependent coordination effects. Preprints require replication; the C-level engineering reports are vendor claims. Even recent professional-workflow evidence observes short recorded sessions, and the read studies do not establish month-scale gains for the owner's situation. [handoff, reqmem, progress, scaling, kolab, anthropic-harness26]

For later testing, use matched episodes and counterbalanced order, a fixed quality rubric, recorded owner activity, and disclosed model/tool versions. Compare each mechanism separately before testing a bundle; keep failures and state-maintenance time in the denominator. These are proposed design choices addressing the measurement and transfer limits found in the literature. No experiment has been performed in this run. [metr25, metr26, metr-survey26, field25]

## Testable hypotheses

The thresholds below are proposed practical decision criteria, not literature effect estimates. Test each against the same acceptance rubric; report per-episode results and uncertainty. Reject a benefit claim if quality worsens or the total owner-time saving disappears after maintaining the added process. [metr25, progress, kolab]

H1: A short evidence-linked handoff plus access to original records will reduce median cold-restart time to the first verified useful action by at least 20% versus raw history alone, without lowering accepted-output rate; measure preparation and restart effort together. Basis: F2–F3. [lme, handoff, somem]
H2: An explicit requirement/decision register with source, authority, applicable time, status, and supersession links will reduce stale-requirement violations by at least 30% versus an undifferentiated summary on episodes containing corrections, retractions, and conflicting reports; count silent overwrites and owner reconciliation time. Basis: F2 and F4. [mab, reqmem, interrupt]
H3: Requiring current evidence pointers for material completion claims will halve unsupported completion claims versus a plain task checklist, while keeping total owner verification and reporting-maintenance time no higher at equal accepted quality. Basis: F5. [progress]
H4: Bounded parallel delegation will reduce elapsed completion time by at least 20% on independently decomposable episodes while holding total owner effort and accepted quality no worse than one agent; the same benefit will not hold on tightly sequential episodes. Basis: F6–F7. [scaling, anthropic-research25, kolab]
H5: Checking preserved requirements and artifact quality at each milestone will reduce regression/rework minutes by at least 20% on later changes versus accepting each latest output in isolation, after including checkpoint overhead. Basis: F4 and F7. [reqmem, slop]
H6: Across at least four weeks of part-time use and 12 resumed episodes, the minimal state-and-handoff bundle will reduce total owner minutes per accepted deliverable by at least 15% versus the baseline, with no drop in rubric score and no increase in agent spend per accepted deliverable; otherwise the bundle fails its proposed efficiency criterion. Basis: F1–F8 and the identified longitudinal gap. [metr25, metr26, handoff, reqmem, progress, scaling]
