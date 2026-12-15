# Agentic Software Engineering Skills

A practical, zero-trust operating kit for engineering with AI coding agents.

This repository translates the methods in *Agentic Software Engineering* by Hao-Yuan Chen (Mark Chen) into 11 installable agent skills for Codex, Claude Code, OpenCode, and Antigravity CLI. The suite helps agents define human-owned outcomes, plan bounded work, execute with stop conditions, preserve useful context, verify independently, and release according to evidence and risk.

The governing idea is simple:

> Humans define success and authority. Agents perform bounded work. Evidence decides whether the work is complete.

## Quick start

Pick your agent. Every skill is a standard `SKILL.md` folder under `plugins/agentic-software-engineering/skills/`, so the same source works across tools.

Install and sign in to your preferred CLI first. Run the commands below in the same Bash-compatible terminal on macOS or Linux with Git installed; on Windows use WSL. The Codex installer and validation/package scripts also require Python 3.9+.

```bash
git clone https://github.com/MarkCodering/DevKits.git agentic-software-engineering
cd agentic-software-engineering
SKILLS="$PWD/plugins/agentic-software-engineering/skills"
```

| Agent | Install | Invoke |
| --- | --- | --- |
| **Codex** | `./scripts/install.sh` | `$trace-agentic-delivery` |
| **Claude Code** | `mkdir -p ~/.claude/skills && cp -R "$SKILLS"/* ~/.claude/skills/` | `/trace-agentic-delivery` or just describe the task |
| **OpenCode** | `mkdir -p ~/.config/opencode/skills && cp -R "$SKILLS"/* ~/.config/opencode/skills/` | Ask the agent; it loads skills by name via its `skill` tool |
| **Antigravity CLI** | `mkdir -p ~/.gemini/config/skills && cp -R "$SKILLS"/* ~/.gemini/config/skills/` | Describe the task; matching skills are activated automatically |

Then start a **new** session so the skills are discovered, and try:

```text
Run this change through TRACE: <describe your task>
```

### Details per agent

**Codex.** The installer validates the repo, registers this checkout as a local Codex marketplace, and installs `agentic-software-engineering`. Requires the [Codex CLI](https://github.com/openai/codex) on `PATH` with `codex plugin` support. You can also run `make install`. Review the scripts before running them; the installer never downloads or executes remote code. Useful flags: `--dry-run` (print commands only), `--no-validate`, `--help`.

**Claude Code.** Use `~/.claude/skills/` for all projects, or `<project>/.claude/skills/` to scope the skills to one repository. Use `ln -s` instead of `cp -R` to keep skills in sync with `git pull`.

**OpenCode.** Use `~/.config/opencode/skills/` globally or `<project>/.opencode/skills/` per project. OpenCode also discovers `.claude/skills/`, so the Claude Code install above works too.

**Antigravity CLI.** Use `~/.gemini/config/skills/` globally or `<project>/.agents/skills/` per workspace. These locations are shared with the Antigravity App. See the [Antigravity skills documentation](https://antigravity.google/docs/skills/#cli-skill-locations).

> Skill directory locations are owned by each tool and can change between releases. If a path above does not work, check the current [Claude Code](https://code.claude.com/docs/en/skills), [OpenCode](https://opencode.ai/docs/skills/), or [Antigravity](https://antigravity.google/docs/skills/) skills documentation; the `SKILL.md` folders themselves need no changes.

### Update

```bash
git pull --ff-only
./scripts/install.sh
```

The installer is safe to re-run.

### Uninstall

```bash
./scripts/install.sh --uninstall   # or: make uninstall
```

### Manual install (no installer)

Download `agentic-software-engineering.zip` and its `.sha256` file from a release, then verify before using:

```bash
shasum -a 256 -c agentic-software-engineering.zip.sha256   # sha256sum -c on Linux
mkdir agentic-software-engineering-plugin
unzip agentic-software-engineering.zip -d agentic-software-engineering-plugin
```

Point your Codex plugin configuration at the extracted folder. See [SECURITY.md](SECURITY.md) for more on verification.

### Troubleshooting

- `Codex CLI was not found on PATH`: install Codex, then open a new shell.
- `python3 is required`: install Python 3.9+, or pass `--no-validate`.
- Skills not visible: start a new Codex task; confirm with `codex plugin list`.
- Validation failure: run `./scripts/validate.sh` and fix the reported items.

### Build and inspect without installing

```bash
make validate test package
```

The plugin and its SHA-256 checksum are written to `dist/`.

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
