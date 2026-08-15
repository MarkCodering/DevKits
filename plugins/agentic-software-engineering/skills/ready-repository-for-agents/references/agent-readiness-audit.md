# Agent-readiness audit

Source: *Agentic Software Engineering*, ch. 5, chs. 19-23, ch. 30. This is an original operational summary.

Score each item 0 (absent), 1 (partial), or 2 (reliable).

| Surface | Evidence to inspect |
| --- | --- |
| Entry points | Architecture map and discoverable product/runtime path |
| Commands | Canonical build, focused test, integration, lint/type, generation, and release commands |
| Executable truth | Types, schemas, invariants, negative tests, dependency rules, CI checks |
| Instruction locality | Small root rules plus scoped component instructions and clear precedence |
| Feedback ladder | Seconds-to-first-signal, deterministic focused tests, representative broad checks |
| Error quality | Expected/actual, identifiers, boundary, structured exit/result |
| Tool design | Narrow affordances, read-only discovery, containment, stable structured output |
| Context retrieval | On-demand repository map with sources and invalidation |
| External state | Durable task records, leases, idempotency, checkpointed jobs |
| Permissions | Separate read, write, execute, external action, and release authority |
| Evaluation | Frozen and rotating repository tasks, negative/abstention cases, production telemetry |
| Reviewability | Narrow diffs, evidence reports, acceptance mapping, known uncertainty |

Prioritize by expected reduction in accepted-delivery latency, review minutes, correction rate, or risk exposure. Re-run the same bounded task to measure behavioral improvement.
