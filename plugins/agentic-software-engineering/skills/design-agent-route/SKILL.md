---
name: design-agent-route
description: "Inspect a real repository and convert an accepted Target Contract into a reviewable Design Scaffold, dependency DAG, bounded write surfaces, proof plan, risk controls, and human decisions. Use before non-trivial implementation, multi-agent execution, cross-component changes, migrations, or work where architecture and integration boundaries matter."
---

# Design Agent Route

Do not modify source while designing the Route unless the user explicitly combines design and implementation. Treat the accepted Target version as authoritative.

## Reconnoiter

- Read repository and component instructions in precedence order.
- Find the real entry points, contracts, tests, build commands, generated surfaces, ownership boundaries, and release path.
- Prefer existing patterns and shared runtime paths.
- Record facts with file, symbol, command, schema, or environment provenance.
- Convert uncertainty into retrieval, a bounded experiment, human decision, or stronger verification.

## Design only the material choices

Generate one to three alternatives where a choice affects interfaces, risk, reversibility, operability, or future work. State tradeoffs and recommend one. Avoid ornamental alternatives.

## Build the DAG

For every node specify objective, inputs, outputs, dependencies, allowed writes, forbidden surfaces, pass predicate, budget, risk, and integration owner. Parallelize only nodes that have stable inputs, disjoint mutable surfaces, independent predicates, and no hidden semantic dependency.

Make integration, migration rehearsal, and cold verification explicit nodes. Map every Target acceptance criterion to one or more checks.

Use [references/design-scaffold.md](references/design-scaffold.md) for the artifact and Route gate.

## Gate

Return `READY_FOR_ASSEMBLE` only when interfaces are stable enough, the DAG represents real dependencies, proof coverage is complete for the risk tier, permissions are bounded, and recovery is designed. Otherwise return a human decision or the smallest reconnaissance action needed.
