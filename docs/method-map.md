# Method map

This map records how the plugin covers *Agentic Software Engineering*, first edition (2026). Page numbers are printed book pages; PDF page numbers include front matter and differ.

| Skill | Primary methods | Book provenance |
| --- | --- | --- |
| `trace-agentic-delivery` | TRACE control loop, stage artifacts, failure routing, six laws | Preface; ch. 2; chs. 11-16; chs. 53-55 |
| `write-target-contract` | ADT, outcome/deliverable/evidence separation, non-goals, predicate families, risk tier | chs. 6-10; ch. 12; secs. 54.1, 55.1 |
| `design-agent-route` | reconnaissance, interface-first design, alternatives, DAG, proof plan, Route gate | ch. 13; secs. 54.2, 55.2, 57.2 |
| `run-bounded-implementation` | issue contract, one-pass default, bounded loop, typed stops, completion packet | chs. 14, 17; secs. 54.3, 55.3, 57.1, 57.7 |
| `distill-context-capsule` | context as cache, memory classes, invalidation, negative knowledge, continuation | chs. 15, 19, 22; secs. 54.4, 55.4, 57.4 |
| `verify-agentic-delivery` | cold verification, verification stack, testing tests, adversarial and operational validation | ch. 16; chs. 24-30; secs. 54.5, 54.7, 55.5, 57.3 |
| `orchestrate-parallel-agents` | task DAG, readiness, isolation, fan-out/fan-in, integration ownership, backpressure | ch. 18; ch. 23; chs. 39-40; secs. 58.4, 58.8 |
| `ready-repository-for-agents` | executable truth, local instructions, feedback ladder, tool interfaces, harness architecture | ch. 5; chs. 19-23; ch. 30 |
| `apply-delivery-playbook` | feature, bug, refactor, migration, API, frontend, infrastructure, AI feature playbooks | chs. 31-38; casebook chs. 46-52 |
| `govern-agentic-release` | risk and permissions, release/canary/rollback, observability, evidence-first PR, governance | ch. 9; chs. 27-29; chs. 41, 44; sec. 55.6 |
| `adopt-agentic-engineering` | positive yield, roles, metrics, maturity model, 30-day and 90-day programs | ch. 4; chs. 42-45; chs. 58-60 |

## Coverage rules

- Treat the book as conceptual authority and the skill as executable compression.
- Summarize methods in original language; do not copy substantial passages.
- Keep human-owned meaning, authority, and release decisions outside autonomous agent consensus.
- Add a separate skill only when it has a distinct trigger, workflow, artifact, and stopping boundary.
- Prefer a reference file over enlarging `SKILL.md` when detail is conditional.

## Non-skill material

The casebook supplies examples and failure lessons rather than independent capabilities. Those lessons are routed into playbook references and checks. The anti-pattern catalog is represented as guardrails across the relevant skills instead of a catch-all anti-pattern skill.
