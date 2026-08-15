---
name: write-target-contract
description: "Convert a software request into a human-owned Target Contract with actionable actors and boundaries, concrete deliverables, layered acceptance predicates, non-goals, constraints, risk, authority, and recovery. Use before coding when requirements are vague, outcome correctness matters, or an agent needs an executable definition of done."
---

# Write Target Contract

Define what must become true without prematurely prescribing implementation.

## Build the contract

1. Name the affected actor or system and the trigger, action, and boundary.
2. State the expected outcome, then list the concrete deliverables that enable it.
3. Add acceptance criteria as given/when/then observations with thresholds and evidence sources.
4. Add protected behavior and compatibility constraints that must remain stable.
5. Exclude plausible adjacent interpretations as non-goals.
6. Classify risk by consequence and reversibility, not diff size.
7. Separate read, write, execute, external-action, and release authority.
8. Define disable, rollback, forward-repair, or safe-stop behavior.
9. Record unresolved human decisions. Do not let agents vote on product meaning.

Use the template and predicate families in [references/target-contract.md](references/target-contract.md).

## Test the Target itself

Reject or revise the Target when:

- the actor, boundary, or desired state is missing;
- a critical adjective has no observable measure;
- deliverables exist but the user or operational outcome is unstated;
- acceptance depends only on builder judgment;
- protected behavior, non-goals, or authority is implicit;
- stateful work lacks a recovery path;
- one contract contains multiple unrelated release decisions.

If no predicate can be designed, stop and return a decision packet. The remaining work is product, architecture, measurement, or risk design rather than implementation.

## Output

Return a versioned Target Contract, acceptance matrix, unresolved decisions, and readiness result: `READY_FOR_ROUTE` or `NEEDS_HUMAN`.
