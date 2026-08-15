---
name: verify-agentic-delivery
description: "Independently verify an agent-produced candidate against its Target, accepted Route, exact diff, and risk tier using scope, static, behavioral, scenario, adversarial, test-quality, and operational evidence. Use for code review, pre-merge validation, failed checks, release decisions, or any correctness claim that should not rely on the builder's summary."
---

# Verify Agentic Delivery

Begin cold. Use the Target, accepted Route, exact candidate, repository, and environment. Treat the builder's narrative and builder-authored tests as untrusted inputs.

## Derive an independent plan

1. Map changed surfaces and unexpected dependencies, configuration, generated files, permissions, or data effects.
2. Identify risk-derived failure classes before reading the claimed proof in depth.
3. Choose the cheapest independent sensor for each class, then add broader checks required by risk.
4. Test the tests with negative cases, mutation/fault injection, properties, differential comparison, or known-bad fixtures when appropriate.

## Verify in order

1. **Scope** - candidate and diff boundary match the accepted contract.
2. **Static** - build, types, lint, dependency, policy, and security analysis.
3. **Behavioral** - focused unit/property and integration/contract behavior.
4. **Scenario** - the intended actor completes the Target outcome end to end.
5. **Adversarial** - identity, authorization, retries, partial failure, malformed input, concurrency, compatibility, and other risk-derived negative space.
6. **Operational** - performance, resilience, migration/recovery, observability, canary, and rollback evidence.

Use [references/evidence-report.md](references/evidence-report.md) for reporting and failure routing.

## Decide honestly

Label every acceptance criterion `PASS`, `FAIL`, or `NOT_TESTED`. Missing evidence is never a pass. Preserve residual uncertainty. Route failure to the earliest likely TRACE stage and identify evidence invalidated by the next change.
