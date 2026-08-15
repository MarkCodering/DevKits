---
name: distill-context-capsule
description: "Compress ongoing engineering work into a source-linked Context Capsule for a fresh agent or human, preserving authoritative Target/Route versions, task state, decisions, evidence pointers, negative knowledge, risks, invalidation rules, and next action. Use at handoffs, context limits, stage boundaries, pauses, or before switching agents."
---

# Distill Context Capsule

Treat context as an engineered cache, not a transcript and not evidence.

## Distill at a semantic boundary

Capture only facts that reduce future rediscovery or preserve control:

- authoritative Target and Route versions;
- repository, branch, exact commit, node state, and dirty state;
- completed deliverables and changed interfaces;
- accepted decisions with authority and source;
- passed evidence as pointers to commands, logs, reports, or commits;
- failed approaches worth not repeating and the observation that rejected them;
- open risks, blockers, and unresolved human decisions;
- next executable action;
- source/version and invalidation condition for each durable assertion.

Use [references/context-capsule.md](references/context-capsule.md) for the schema and promotion rules.

## Exclude

Exclude conversational filler, hidden reasoning, unsupported conclusions, abandoned speculation, secrets, copied logs when a stable pointer exists, and historical detail with no expected reuse value.

Never compress away product authority, permissions, risk tier, recovery semantics, or missing evidence. Never promote a model summary into truth merely because it is concise.

## Validate

Ask whether a fresh actor can state the current objective, inspect the exact candidate, distinguish decisions from hypotheses, locate every claimed proof, see what can invalidate the capsule, and execute the next step without reading the transcript. If not, revise the capsule.
