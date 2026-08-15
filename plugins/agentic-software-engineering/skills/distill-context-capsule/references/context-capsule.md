# Context Capsule

Source: *Agentic Software Engineering*, chs. 15, 19, 22; secs. 54.4, 55.4, 57.4. This is an original operational summary.

```markdown
# Context Capsule
Target / Route version:
Repository / branch / commit:
Current node and state:

## Completed deliverables
- artifact / location / version

## Changed interfaces
- contract / before / after / consumers

## Decisions
- decision / authority / source / date

## Evidence already passed
- claim / exact artifact / environment / candidate

## Negative knowledge
- attempted path / observation / why rejected / when to reconsider

## Open risks and blockers
- risk / impact / owner / resolution mechanism

## Next executable action
- action / inputs / predicate / budget

## Sources and invalidation
- assertion / source+version / invalidate when
```

## Memory classes

- **Task state**: current, mutable, stored outside the model.
- **Repository knowledge**: durable maps and conventions, promoted only after verification.
- **Evidence**: immutable-enough artifact tied to candidate, environment, procedure, and result.

Forget aggressively when sources change. Preserve negative knowledge only when it is likely to prevent costly rediscovery.
