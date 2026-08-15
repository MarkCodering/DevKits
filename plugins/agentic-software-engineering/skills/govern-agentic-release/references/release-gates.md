# Release gates

Source: *Agentic Software Engineering*, ch. 9, chs. 27-29, 41, 44; sec. 55.6. This is an original operational summary.

## Decision packet

```markdown
Target / Route / candidate:
Risk tier and consequence:
Evidence report:
Supply-chain and privilege review:
Rollout shape and cohort:
Service/user predicates:
Observation window and owner:
Rollback/disable triggers:
Recovery rehearsal artifact:
Residual uncertainty:
Named release authority:
Decision and rationale:
```

## Red-risk gate

- Named human Target and Route approval exists.
- Ordinary coding runs cannot access production credentials or release authority.
- Rehearsal represents production scale and state.
- Security and privilege boundaries received independent review.
- Backup, recovery, disable, or forward repair was exercised.
- Canary or observation cohort is bounded.
- Hard rollback/disable predicates are encoded and monitored.
- On-call and release owners are identified.
- Evidence lineage is complete for the exact final candidate.

Exceptions are first-class records with owner, rationale, expiration, compensating control, and review date. Keep policy outside prompts.
