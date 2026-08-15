---
name: orchestrate-parallel-agents
description: "Design and run safe parallel coding-agent work as an isolated dependency DAG with readiness checks, worktree or environment leases, bounded child authority, versioned artifacts, explicit integration ownership, fan-in verification, and review backpressure. Use when two or more independent tasks could run concurrently or when agent swarms risk shared-state conflicts."
---

# Orchestrate Parallel Agents

Parallelize a task graph, not a conversation chain. Do not create nested delegation unless the caller explicitly authorizes it and the parent budget includes every child.

## Prove readiness

A node is ready only when its inputs and interface versions are frozen, predecessors pass, write and runtime state are isolated, output and pass predicate are inspectable, and the integration owner is known.

If agents need each other's evolving explanations, share a mutable worktree, edit the same core surface, depend on unresolved product meaning, or compete for irreversible external state, serialize the work.

## Fan out

- Give each node one objective, one issue contract, one mutable branch/worktree/environment, and inherited global limits.
- Keep coordinator authority over adding DAG nodes or expanding scope.
- Exchange versioned artifacts and completion packets, not hidden chat state.
- Use leases and idempotent actions for shared control-plane resources.
- Prefer event-driven wakeups to infinite polling.

## Fan in

Make integration a first-class node with an owner, base version, compatibility checks, combined acceptance checks, and cold verification. Recompute evidence whose inputs changed during integration.

Read [references/parallel-dag.md](references/parallel-dag.md) for the readiness matrix, lease record, and efficiency checks.

## Apply backpressure

Limit dispatch when completed candidates arrive faster than verification and review can service them. More agents increase work-in-progress, not delivery, when the review queue is saturated.
