---
name: ready-repository-for-agents
description: "Audit and improve a codebase as an agent engineering harness by making important truth executable, instructions local, feedback fast, errors informative, tools narrow, context retrievable, state external, and evaluation representative. Use when coding agents waste searches, miss commands or boundaries, receive stale mega-prompts, or behave inconsistently across a repository."
---

# Ready Repository for Agents

Treat repository structure, tools, tests, sandbox, state, and feedback as part of the runtime.

## Observe before redesigning

Give a fresh agent a representative bounded task and inspect its first actions. Record unnecessary search, ambiguous entry points, missing commands, slow sensors, opaque failures, generated-file traps, permission surprises, and stale instructions.

## Improve the shortest path to truth

1. Encode architectural, schema, security, and generated-file invariants in types, tests, dependency rules, schemas, or CI where practical.
2. Put durable repository commands and hard boundaries in a small root instruction file; put component rules near the component; put task decisions in the issue.
3. Provide a feedback ladder from syntax/type checks through focused tests to production-like rehearsal.
4. Make failures structured and causal: expected, actual, identifier, boundary, and next diagnostic signal.
5. Design tools with narrow parameters, read-only discovery by default, containment, deterministic output, and evidence-friendly provenance.
6. Retrieve context on demand; store task state outside the model; invalidate cached knowledge when sources change.
7. Build an internal evaluation set representing repository tasks, failure modes, abstention, safety, and tool use.

Use [references/agent-readiness-audit.md](references/agent-readiness-audit.md) to score and prioritize improvements.

## Deliver

Return observed friction with evidence, a prioritized remediation DAG, fast wins, structural investments, owner, success metric, and a repeat task that measures improvement. Do not claim readiness from documentation edits alone.
