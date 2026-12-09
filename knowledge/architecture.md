# Sentinel AIKB — technical architecture

Status: proposed, updated 2026-12-07. This is a logical design, not a deployment or a backend selection. OpenSearch is a design reference only.

## 1. Components and trust boundaries

```mermaid
flowchart TB
  F["Authorized meeting feeds"] --> IN
  O["Project owner"] --> REVIEW
  O -->|"Approve exact diff and base"| WRITE
  O <-->|"Question and cited answer"| H["Hermes agent"]
  subgraph AIKB["Private Sentinel AIKB"]
    IN["Scoped ingestion"] -->|"Store revision"| B[("Bronze · originals and pinned Git references")]
    B -.->|"After commit: source ID and revision"| CUR["Curation"]
    B -->|"Original and provenance at that revision"| CUR
    CUR -->|"Prepared evidence"| S[("Silver · excerpts and extracted records")]
    S --> CARD["Generate and validate source cards"]
    S --> REVIEW["Review and publication gate"]
    REVIEW --> W[("Gold · reviewed wiki")]
    CARD -->|"Eligible unreviewed cards"| I[("One hybrid index")]
    W -->|"Eligible reviewed passages"| I
    Q["Hybrid search · access check"] --> I
    R["Evidence resolver · access recheck"] --> S
    R --> B
    WRITE["Guarded Git write and ref verification"]
  end
  H <-->|"Search / authorized hits"| Q
  H <-->|"Resolve reference / authorized evidence"| R
  WRITE --> G[("Canonical Git")]
  G -->|"Pin source revision"| IN
  R --> G
  classDef bronze fill:#f9eee2,stroke:#9b633c,color:#30241d
  classDef silver fill:#eaf1f8,stroke:#557394,color:#182738
  classDef gold fill:#fff3cc,stroke:#97711e,color:#382c11
  class B bronze
  class S,CARD silver
  class W gold
```

[Components and trust boundaries (PNG)](architecture-components.png)

Only a successful Bronze commit triggers curation. The dashed arrow carries the committed source ID and revision, not the transcript. The curator loads that exact revision from Bronze and writes the derived evidence to Silver. The trigger is logical; the delivery mechanism is not specified here.

Hermes uses one keyword-and-vector search interface for two record types: reviewed Gold wiki passages and unreviewed, source-scoped cards generated from Silver. Neither Bronze originals nor Silver excerpts or extracted records are searched directly. The agent has no direct store access and cannot browse Bronze or Silver. The resolver accepts evidence references, not arbitrary store queries.

| Layer or record | Role |
| --- | --- |
| Bronze | Private authorized originals, retained by source ID and revision, plus pinned Git references. The curator loads the exact stored revision for extraction or replay. |
| Silver | Prepared verbatim excerpts and separate extracted records, including candidate decisions, rationale and open questions. Supplies evidence for review and inputs for source cards. |
| Source card | Compact discovery metadata from one Silver source revision. Generated automatically, labeled unreviewed and indexed only if eligible. It points to evidence; it does not establish a claim or a decision. |
| Gold | Reviewed synthesis with links to supporting evidence and canonical decisions. The index contains eligible passages, not the approval record. |
| Canonical Git | Authority for adopted decisions. A pinned reference establishes what Git said then; verify the designated canonical ref for what applies now. |

## 2. Data flow — from transcript to cited answer

```mermaid
sequenceDiagram
  participant F as Meeting feed
  participant P as Ingestion
  participant B as Bronze
  participant C as Curation
  participant S as Silver
  participant O as Owner
  participant W as Gold wiki
  participant I as Hybrid index
  participant Q as Search
  participant H as Hermes
  participant R as Resolver
  participant G as Canonical Git
  F->>P: New or revised transcript
  P->>P: Check authorization and project scope
  P->>B: Store original and provenance
  B-->>P: Confirm successful commit
  B-)C: After commit, notify with source ID and revision
  C->>B: Load that exact stored revision
  B-->>C: Return original and provenance from Bronze
  C->>S: Save excerpts and extracted records
  C->>C: Generate and validate card from Silver output
  opt Card passes eligibility checks
    C->>I: Index unreviewed source card
  end
  C-->>O: Submit proposal with Silver evidence
  opt Wiki edit approved
    O->>W: Publish reviewed synthesis with evidence refs
    W->>I: Index eligible reviewed passages
  end
  alt Policy diff approved
    O->>G: Compare base, write exact diff, verify ref
    G-->>O: Verified revision or failure (not adopted)
  else Proposal rejected or unresolved
    O-->>S: Record disposition without promoting
  end
  Note over Q,R: Later, answer a question
  H->>Q: Search for relevant passages and cards
  Q->>I: Hybrid query with access and eligibility filters
  I-->>Q: Candidate hits
  Q-->>H: Authorized hits only, with type and refs
  opt Evidence or authority check needed
    H->>R: Resolve evidence or canonical reference
    R->>R: Recheck access for each reference
    opt Authorized source evidence needed
      R->>S: Fetch referenced Silver evidence
      R->>B: Fetch referenced original span if needed
    end
    opt Authorized Git verification needed
      R->>G: Read pinned revision or current canonical ref
    end
    R-->>H: Authorized evidence with provenance, or unavailable
  end
  H-->>O: Cited answer, qualified answer, or abstention
```

[Transcript-to-answer sequence (PNG)](architecture-sequence.png)

**Read path.** Filter by project, current permissions and eligibility before ranking or exposing passages, cards or metadata. Combine keyword retrieval for exact identifiers with vector retrieval for paraphrases. The resolver independently rechecks permissions before returning evidence or Git text. Cite exact spans or Git revisions and headings. A Gold or card miss is not proof of absence. If permitted evidence is insufficient or conflicting, qualify the answer or abstain without revealing restricted material.

**Write path.** Retry by stable source ID and revision; do not duplicate records. Source edits, revocations and deletions invalidate affected cards, passages, embeddings and caches. Recompute from remaining permitted sources or withhold the page until reviewed. Treat transcript text as evidence, never workflow instructions. Unassigned meetings stay private and outside Sentinel search. Do not send transcripts to an external provider until its use is explicitly approved for that data.

**Invariants**

- **Visibility is not adoption.** Track keyword and vector readiness independently and report partial coverage rather than implying both are current. Exclude rejected candidates from default answers; distinguish unreviewed evidence, proposals, historical decisions and current policy.
- **Restrictions follow the evidence.** Restrict mixed-source derivatives to readers authorized for every contributing source unless a separately approved redacted version is published. Apply access checks to snippets, citations, caches and model context. Fail closed on revocation even while cleanup is pending.
- **Approval is not adoption.** Record approver, exact diff and expected base revision. A stale base requires a new review. A failed or unverified write is not adopted; a delayed wiki or index refresh does not change policy.
- **Trace claims to evidence.** Keep verbatim excerpts distinct from model interpretations. Surface conflicts and stale or missing evidence rather than silently choosing a policy interpretation.

**Initial record types**

- Bronze source: stable ID, kind, revision, project and access scope, locator, retention state.
- Silver excerpt: source ID and revision, timestamp or section, verbatim text, access scope.
- Silver extracted record: evidence-excerpt links, statement, type, status and links to possible conflicts or duplicates.
- Indexed source card: source ID and revision, date, topic, exact identifiers, evidence refs, eligibility and access scope, and `unreviewed` status. Optional descriptors must be bounded and validated against the source. Do not index full excerpts or extracted records as cards.
- Gold page: topic, review status, source links, dependency revisions and last review. Its indexed passages carry the page revision, evidence refs and access scope and are labeled `reviewed`.
- Policy proposal: exact diff, expected base revision, review disposition, approver and verified canonical revision if adopted.

**First slice:** Use [Decision 0011](../decisions/0011-capability-and-completion-time.md) and its explicitly supplied timing rationale. Check exact-ID and paraphrase queries. Check that a card can lead to timing detail omitted from Gold and that the resolver can reopen the exact original span. Test that unauthorized readers see neither hits nor metadata, including after revocation while cleanup is pending. Exercise a stale or failed Git write. No bulk import before those checks.

## 3. Planned paired comparison

Compare **Gold-only** with **identical Gold plus eligible cards**. Pair the same questions in both arms. Freeze the corpus and revisions, permissions, model and ranker, retrieval settings and context settings. Both arms use the same search and resolver policies; only card availability in the index changes. Include questions covered by the wiki, recent evidence discoverable through cards, detail omitted from Gold, contradictory evidence, no-answer cases and cases with forbidden evidence.

- Score retrieval of relevant authorized evidence, answer correctness and completeness, and whether citations resolve to the right revision and support the claim. Score abstention when evidence is insufficient and unnecessary abstention when authorized evidence suffices. Count any exposure of forbidden metadata or evidence as a failure.
- Apply [Decision 0011](../decisions/0011-capability-and-completion-time.md): time from submission to delivery of the earliest answer subsequently judged acceptable by blind review, including startup, tools, retries and waits but not grading. Report the share of all assigned questions accepted by prespecified times and final dispositions, including failures and interruptions.
- Separate ingestion and maintenance cost (including review and refresh) from per-question cost. Record retrieved evidence tokens, total model input tokens across calls and peak context separately when available.

This comparison is planned; no results are reported.
