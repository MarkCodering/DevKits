# Design Scaffold

Source: *Agentic Software Engineering*, ch. 13; secs. 54.2, 55.2, 57.2. This is an original operational summary.

```markdown
# Design Scaffold: <target version>

## Current system
- relevant entry points, contracts, state, tests, and release path with sources

## Material alternatives
| Option | Interface delta | Benefits | Cost/risk | Reversibility |
| --- | --- | --- | --- | --- |

## Recommended design
- decision and rationale:
- interface/schema changes:
- compatibility strategy:

## Task DAG
| Node | Objective | Depends on | Allowed writes | Output | Pass predicate | Owner |
| --- | --- | --- | --- | --- | --- | --- |

## Proof plan
| Acceptance ID | Cheapest sensor | Broader check | Operational check | Negative/adversarial case |
| --- | --- | --- | --- | --- |

## Risk, authority, and recovery
- risk per node:
- permissions/environments:
- integration owner:
- rollout and recovery:

## Human decisions
- question / options / recommendation / downstream invalidation
```

## Route gate

- The real implementation and contract boundaries are identified.
- Important interfaces are versioned, schema-backed, or fixture-backed before fan-out.
- Shared writes are serialized or assigned to one integration owner.
- Each node is independently inspectable and locally testable.
- Proof covers negative, compatibility, performance, security, migration, and recovery cases implied by risk.
- New dependencies and permissions are justified.
- The rollout and recovery path exist before implementation.
