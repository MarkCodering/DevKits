# TRACE control loop reference

Source: *Agentic Software Engineering*, chs. 2, 11-16, 53-55. This is an original operational summary.

## Six laws

1. Bound every loop with a predicate, budget, write boundary, artifact, and escalation path.
2. Parallelize independent work; serialize dependencies, shared mutable state, and release authority.
3. Create an observable predicate before starting autonomous work.
4. Design intent, architecture, constraints, risk, and proof before compiling the execution prompt.
5. Treat models, generated code, existing code, tests, dependencies, and deployments as untrusted until risk-appropriate evidence exists.
6. Optimize accepted, verified utility per token, time, review attention, rework, coordination, and risk.

## Artifact chain

| Stage | Required artifact | Gate question |
| --- | --- | --- |
| Target | Target Contract | Is success human-owned, bounded, and observable? |
| Route | Design Scaffold and task DAG | Can nodes execute with stable interfaces and a complete proof plan? |
| Assemble | Issue Contract and completion packet | Did bounded work satisfy its exact predicate without scope drift? |
| Compress | Context Capsule | Can a fresh actor continue without trusting unsupported memory? |
| Evaluate | Evidence Report | Does independent evidence prove source and outcome correctness at the required risk? |

## Typed return states

- `PASS`: all required predicates pass on the exact candidate.
- `NEEDS_HUMAN`: product meaning, authority, risk acceptance, or release judgment is unresolved.
- `SCOPE_EXPANSION`: success requires writes, dependencies, permissions, or outcomes outside the contract.
- `MISSING_EVIDENCE`: a claim cannot be supported with the available environment or sensor.
- `FAILED_PREDICATE`: include exact reproducer, observed/expected result, earliest failed stage, preserved evidence, invalidated evidence, and next bounded action.
- `BUDGET_EXHAUSTED`: stop with progress, evidence, unresolved hypotheses, and the smallest useful next action.

## Default risk tiers

- **Green**: reversible, isolated, no sensitive data or production authority. Automated gates may suffice.
- **Yellow**: user-visible, shared contracts, dependencies, or moderate operational consequence. Require human design/review and staged release.
- **Red**: irreversible state, privileges, secrets, money, safety, compliance, or broad production impact. Require named human Target/Route/release authority, independent review, representative rehearsal, and tested recovery.
