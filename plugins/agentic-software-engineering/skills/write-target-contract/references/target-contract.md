# Target Contract template

Source: *Agentic Software Engineering*, chs. 6-10, 12; secs. 54.1, 55.1. This is an original operational summary.

```markdown
# Target Contract: <name> / v<version>

## Outcome
- actor/system:
- trigger and boundary:
- state that becomes true:

## Deliverables
- product behavior:
- code/contracts:
- tests/evals:
- data/migration:
- documentation/operations:

## Acceptance matrix
| ID | Given | When | Then / threshold | Evidence source | Required |
| --- | --- | --- | --- | --- | --- |

## Protected behavior and constraints
- compatibility:
- security/privacy/compliance:
- performance/reliability:
- architectural or technology constraints:

## Non-goals
- plausible adjacent behavior intentionally excluded

## Risk and authority
- tier and rationale:
- allowed read/write/execute/external/release authority:
- required human gates:

## Recovery
- disable/rollback/forward repair:
- recovery predicate:

## Unresolved decisions
- owner / deadline / downstream impact
```

## Predicate families

- **Exact**: equality, schema, response code, file set, deterministic output.
- **Threshold**: latency, error rate, resource use, accuracy, accessibility score.
- **Invariant**: authorization, isolation, ordering, conservation, compatibility.
- **Scenario**: actor completes an end-to-end user or operational journey.
- **Named judgment**: a specified human accepts design, copy, risk, or policy using a rubric.

Layer predicates from cheap and local to expensive and realistic. Validate the sensor itself with negative cases, mutation, comparison, or a known failing fixture when practical.
