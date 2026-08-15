# Agentic Software Engineering Skills

A practical, zero-trust operating kit for engineering with AI coding agents.

This repository translates the methods in *Agentic Software Engineering* by Hao-Yuan Chen (Mark Chen) into 11 installable Codex skills. The suite helps agents define human-owned outcomes, plan bounded work, execute with stop conditions, preserve useful context, verify independently, and release according to evidence and risk.

The governing idea is simple:

> Humans define success and authority. Agents perform bounded work. Evidence decides whether the work is complete.

## Install

Clone or download the repository, then run:

```bash
./scripts/install.sh
```

The installer registers this checkout as a local Codex marketplace and installs `agentic-software-engineering`. Start a new Codex task after installation so the skills are discovered.

To inspect without installing:

```bash
./scripts/validate.sh
./scripts/package.sh
```

The packaged plugin is written to `dist/agentic-software-engineering.zip`.

## Skill catalog

| Skill | Use it to |
| --- | --- |
| `$trace-agentic-delivery` | Coordinate a change through Target, Route, Assemble, Compress, and Evaluate. |
| `$write-target-contract` | Turn an ambiguous request into actionable, deliverable, testable intent. |
| `$design-agent-route` | Inspect a repository and produce a dependency-aware task graph and proof plan. |
| `$run-bounded-implementation` | Execute one issue inside explicit write, budget, authority, and stop boundaries. |
| `$distill-context-capsule` | Produce a compact continuation record without confusing memory with evidence. |
| `$verify-agentic-delivery` | Cold-verify scope, behavior, risk, outcome, and operational readiness. |
| `$orchestrate-parallel-agents` | Fan out independent work safely and make integration a first-class node. |
| `$ready-repository-for-agents` | Improve executable truth, local instructions, feedback, tools, and harness design. |
| `$apply-delivery-playbook` | Apply task-specific controls for features, bugs, refactors, migrations, APIs, UX, infrastructure, or AI features. |
| `$govern-agentic-release` | Separate merge from release and design canary, rollback, evidence lineage, and human authority. |
| `$adopt-agentic-engineering` | Assess maturity and stage a 30- or 90-day organizational adoption program. |

See [Method map](docs/method-map.md) for chapter-level provenance, skill boundaries, and coverage.

## How the suite fits together

`$trace-agentic-delivery` is the coordinator. It calls for the focused skills only when their deeper procedure is needed. Each focused skill is self-contained, has narrow trigger language, and points to one local reference containing its template, checklist, or decision table.

The design avoids a mega-skill and avoids copying the book into agent context. The skills contain concise, original operational summaries. The source book remains the authoritative explanation.

## Repository layout

```text
.agents/plugins/marketplace.json       Repo-local Codex marketplace
plugins/agentic-software-engineering/  Plugin manifest and skill sources
docs/                                  Method coverage and maintenance policy
scripts/                               Install, validate, and package tooling
tests/fixtures/                         Safe examples for validation
dist/                                   Generated release archives (ignored)
```

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md). Changes should preserve narrow skill boundaries, source provenance, zero-trust semantics, and validation coverage. New methods need a concrete trigger, an output artifact, a stop rule, and a source-map entry.

## Source and licensing

The book is copyright 2026 Hao-Yuan Chen (Mark Chen), all rights reserved. This repository does not redistribute the manuscript. It contains newly authored summaries, procedures, and templates derived from the book with attribution.

Repository code and skill text are licensed under Apache-2.0. The book, its typesetting, and substantial excerpts are not covered by that license. See [NOTICE](NOTICE).

## Status

This is the initial publication-ready source tree (`0.1.0`). Before public release, choose a remote repository URL, create the hosting repository, and attach the generated zip to the first release.
