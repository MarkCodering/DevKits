---
name: trace-agentic-delivery
description: "Coordinate end-to-end software work through the TRACE control loop: Target, Route, Assemble, Compress, and Evaluate. Use for substantial features, bug fixes, migrations, refactors, incidents, or multi-stage coding-agent work that needs explicit artifacts, gates, failure routing, and evidence-backed completion."
---

# TRACE Agentic Delivery

Run software delivery as a verifiable control loop. Keep product meaning and authority human-owned; let agents perform bounded work; let evidence determine completion.

## Establish the control envelope

Before execution, record:

- objective and affected actor;
- authority owner and risk tier;
- write, execute, external-action, and release boundaries;
- observable completion predicate;
- hard budget, escalation path, and recovery path.

Do not start an autonomous loop without all six. Do not treat a prompt, model claim, passing builder-authored test, or high activity level as proof.

## Run TRACE

1. **Target** - Define the outcome, deliverables, acceptance predicates, constraints, non-goals, protected behavior, risk, and recovery. Use `$write-target-contract` when intent is ambiguous or high-risk.
2. **Route** - Inspect the real repository, freeze relevant interfaces, choose material design decisions, build a dependency DAG, assign write surfaces, and map a proof ladder to every acceptance criterion. Use `$design-agent-route` for non-trivial work.
3. **Assemble** - Dispatch one coherent issue per bounded executor. Require search-before-edit, the cheapest useful check after the smallest change, typed stops, exact evidence, and immediate stop after success. Use `$run-bounded-implementation` for each node.
4. **Compress** - At semantic boundaries, save only durable task state, decisions, interface versions, evidence pointers, negative knowledge, open risk, invalidation rules, and the next action. Use `$distill-context-capsule`.
5. **Evaluate** - Start cold from Target, accepted Route, exact candidate diff, and repository. Verify scope, static properties, behavior, scenarios, adversarial cases, and operations according to risk. Use `$verify-agentic-delivery`.

Read [references/trace-control-loop.md](references/trace-control-loop.md) for the stage gates, typed failure routing, and core artifact set.

## Route failures precisely

Send a failure to the earliest likely defective stage:

- wrong or ambiguous outcome -> Target;
- architecture, interface, dependency, proof, or permission defect -> Route;
- implementation defect inside accepted scope -> Assemble;
- stale or unsupported continuation state -> Compress;
- missing, weak, or invalid evidence -> Evaluate.

Preserve evidence that remains valid. Rerun only checks whose inputs or assumptions changed.

## Stop

Stop when all Target predicates and required checks pass on the exact candidate, the diff remains in scope, residual uncertainty is visible, and the authorized release decision is made. Record adjacent improvements as new work.
