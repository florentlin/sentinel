# 0003 — Fictional scenario and preregistration

- Date: 2026-09-23
- Status: accepted

## Context

The POC requires a known ground truth. Client data is confidential ([A9](../1-state-of-the-art/a9-security.md)).

## Decision

1. The first experimental testbed is a fictional scenario (Fromagerie Valmerin). No real client data enters the repo.
2. The ground truth is committed before any run, and the git timestamp serves as proof (preregistration). It is never placed in the context of an agent under evaluation.
3. A second scenario, written by someone else or drawn from an anonymized real project, will be used to limit author bias.

## Consequences

- Results remain reproducible and publishable.
- External validity is limited as long as the second scenario does not exist.
