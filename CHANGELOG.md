# Changelog

All notable project changes are documented here. The project follows Semantic Versioning.

## Unreleased

- Installer: add `--help`, `--dry-run`, `--uninstall`, `--no-validate`; idempotent re-runs; clear errors for missing `codex`/`python3`; `make install` and `make uninstall`.
- Validation: remove hardcoded user path; optional external validator via `SKILL_VALIDATOR`.
- Hardening: reject symlinks, stray executables, oversized files, likely secrets, home-directory paths, and escaping links; packager refuses symlinks and writes a SHA-256 checksum.
- CI: pin actions to commit SHAs, disable credential persistence, split read-only build from publish job, publish checksum, add Dependabot and CODEOWNERS.
- Docs: prerequisites, update, uninstall, manual install, troubleshooting, response timelines, checksum verification.

## 0.1.0 - 2026-08-15

- Publish the repo-local Codex marketplace and plugin manifest.
- Add 11 TRACE-based agentic software engineering skills.
- Add chapter-level method provenance and maintenance policy.
- Add install, standalone validation, package, and release tooling.
- Add OSS governance, contribution, security, citation, notice, and license files.
