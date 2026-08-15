---
name: run-bounded-implementation
description: "Execute one agent coding issue under an explicit objective, write boundary, budget, pass predicate, authority model, and typed stop conditions. Use when implementing a scoped DAG node, correcting a failed predicate, or preventing autonomous coding from drifting into retries, cleanup, new dependencies, or product decisions."
---

# Run Bounded Implementation

Accept one coherent objective and one authoritative Target/Route version. Refuse an open-ended instruction such as “keep improving.”

## Preflight

Confirm base commit, allowed and forbidden paths, deliverables, exact pass predicates, retry/time/tool budget, environment, permissions, escalation owner, and completion artifact. If any critical item is absent, stop before editing.

## Execute

1. Search for the existing implementation, conventions, tests, and generation path.
2. Reproduce or characterize current behavior when changing existing code.
3. Make the smallest change capable of falsifying or satisfying the current hypothesis.
4. Run the cheapest relevant sensor, then climb the proof ladder required by the issue.
5. Preserve passed evidence unless the new edit invalidates its inputs.
6. Inspect the final diff for scope, generated files, dependencies, permissions, and unintended behavior.
7. Stop immediately when the predicate passes. Queue adjacent cleanup separately.

Use [references/issue-contract.md](references/issue-contract.md) for the input and completion packet.

## Typed stops

- Product/risk/architecture meaning changes -> `NEEDS_HUMAN`.
- A forbidden path, dependency, permission, or outcome is required -> `SCOPE_EXPANSION` before changing it.
- The environment cannot establish a required claim -> `MISSING_EVIDENCE`.
- The budget expires -> `BUDGET_EXHAUSTED` with useful state.
- A predicate fails -> `FAILED_PREDICATE` with exact reproducer and earliest likely TRACE stage.

Never turn a long-running backfill, poller, migration, or soak test into long-running model reasoning. Build or invoke checkpointed software and let the agent handle bounded exceptions.
