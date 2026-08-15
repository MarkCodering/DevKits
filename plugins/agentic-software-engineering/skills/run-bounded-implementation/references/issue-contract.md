# Issue and completion contracts

Source: *Agentic Software Engineering*, chs. 14, 17; secs. 54.3, 55.3, 57.1, 57.7. This is an original operational summary.

## Issue Contract

```markdown
# Issue <node id>
Target / Route version:
Base commit:
Objective:
Inputs and stable interfaces:
Allowed writes:
Forbidden surfaces:
Deliverables:
Pass predicates:
Required checks:
Budget and retry cap:
Permissions/environment:
Dependencies and downstream consumer:
Typed escalation owner:
```

## Completion packet

```markdown
State: PASS | NEEDS_HUMAN | SCOPE_EXPANSION | MISSING_EVIDENCE | FAILED_PREDICATE | BUDGET_EXHAUSTED
Candidate commit/diff:
Changed files and why:
Exact commands/checks and results:
Acceptance mapping:
Deviations from Route:
Residual uncertainty and risk:
Evidence invalidated by later changes:
Follow-up issues, not included:
```

## Scope expansion request

State the current node, current allowed surface, additional surface, evidence that it is required, risk impact, and smallest expansion. Confirm that no additional surface was changed before approval.
