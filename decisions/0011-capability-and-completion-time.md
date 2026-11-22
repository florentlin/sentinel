# 0011 — Evaluate capability and time to completion

- Date: 2026-11-22
- Status: adopted on continuation after the owner's Lot 2 review, 2026-11-22

## Context

[Decision 0009, M3](0009-critique-triage.md#decision) originally counted an unfinished task at a fixed token or time limit as a failure. The owner wants to know what a configured model and harness can deliver, how long a user waits, and whether coordination slows down work that should take minutes.

## Decision

1. In the primary comparison, give each configuration the same starting artifacts, request, ordinary tool access and acceptance criteria. Let it use its configured effort and stop normally. Pin and publish the configuration, including its native limits. Within an overlay comparison, hold the model, harness and effort settings fixed. Across different stacks, attribute a difference to the whole configuration.
2. Time from submission to delivery of the artifact subsequently judged acceptable. Include startup, tools, retries and waits that the user experiences. Take the clock once across parallel workers. Report active owner minutes, grading time and resource consumption separately. Record cold or warm startup for local inference and distinguish quota waits from active execution for hosted systems.
3. Blind-review every delivered pilot artifact. For every assigned task record accepted, ended without an accepted result, or interrupted, with the reason and resources used. Preregister an operational stop for runaway or unavailable systems. An interrupted attempt has no accepted delivery by its stop time and unknown eventual completion. Show the share of **all** tasks accepted by prespecified elapsed times, plus final dispositions. Timing only the successful tasks would hide fast failures and abandoned work. If the main batch reviews a probability sample of deliveries, estimate acceptance using its sampling weights and report the uncertainty.
4. Include routine short tasks and longer project work. Before evaluation, classify the tasks using timed practitioner pilots on development examples and freeze the criteria. Report acceptance and elapsed time by group. Reserve equal-resource comparisons for questions about efficiency, including how much of a delegation gain can be explained by additional inference.

## Alternatives considered

- **A common per-task ceiling for every result.** This answers what can be delivered within a deadline or allowance. A capable but slower configuration can run out of time before producing an acceptable artifact.
- **Run to completion and publish only average time.** A configuration may fail or never finish. Acceptance over all assigned tasks makes that outcome visible.

## Consequences

This replaces M3 for the primary comparison. M3 still applies to explicitly budgeted experiments and real task deadlines. The batch spending limit, episode pairing, power analysis and owner review in [the methodology](../0-framing/methodology.md) still apply. The existing decision rule uses quality, money and owner minutes. If one configuration is meaningfully slower, present that trade to the owner alongside the rule's result.
