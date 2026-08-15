# Parallel DAG controls

Source: *Agentic Software Engineering*, chs. 18, 23, 39-40; secs. 58.4, 58.8. This is an original operational summary.

## Readiness matrix

| Check | Ready when |
| --- | --- |
| Dependencies | Every predecessor artifact exists and passes its predicate. |
| Interface | Contract/schema/fixture version is frozen for the node. |
| Writes | Mutable files and generated artifacts do not overlap, or one owner is assigned. |
| Runtime | Database, ports, caches, credentials, and external resources are isolated. |
| Authority | Child cannot expand DAG, product meaning, or release authority. |
| Output | Completion artifact and consumer are named. |
| Integration | Fan-in owner, order, and combined checks are defined. |

## Lease record

```yaml
node: N3
owner: agent-or-human-id
base_commit: abc123
worktree_or_environment: path-or-id
allowed_writes: [path/]
external_resources: [test-db-id]
expires_at: timestamp
completion_artifact: location
```

## Operational measures

- Estimate serial critical-path duration.
- Measure actual parallel elapsed time plus integration overhead.
- If parallel time plus integration is not lower, investigate coupling, duplicate discovery, slow fan-in, or review saturation.
- Track arrival rate of agent completions versus verification service rate; throttle before the queue grows without bound.
