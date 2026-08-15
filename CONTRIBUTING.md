# Contributing

Thank you for helping make agentic software delivery more verifiable and maintainable.

## Before opening a change

- Search the skill catalog and method map for the closest existing boundary.
- Open an issue for a new skill or a behavior-breaking workflow change.
- Keep examples vendor-neutral unless the capability is inherently product-specific.
- Never add proprietary repository data, secrets, benchmark answers, or the source manuscript.

## Develop

1. Edit a skill under `plugins/agentic-software-engineering/skills/`.
2. Keep frontmatter limited to `name` and `description`.
3. Use imperative instructions and keep `SKILL.md` concise.
4. Put conditional detail in a directly linked `references/` file.
5. Update `docs/method-map.md` when coverage or provenance changes.
6. Run `./scripts/validate.sh`.

## Contribution quality bar

A contribution should have an explicit scope, a realistic trigger prompt, a deterministic or named-human completion condition, no unsupported correctness claims, and no leftover placeholders. Safety or authority changes require a rationale in the pull request.

## Pull requests

Describe the intent, affected skills, validation commands and results, source provenance, residual uncertainty, and compatibility impact. Prefer small changes that can be reviewed independently.

By contributing, you agree that your contributions are licensed under Apache-2.0 and that you have the right to submit them.
