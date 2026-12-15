# Security policy

## Reporting

Do not open a public issue for a vulnerability that could expose secrets, enable unsafe tool execution, bypass authority boundaries, or compromise generated release artifacts. Contact the repository maintainers privately through the hosting platform's security advisory feature.

Include the affected version, reproduction conditions, impact, and the smallest safe evidence package. Do not include live credentials or sensitive customer data.

## Scope

The repository contains instruction and packaging code. Security issues include prompt-injection paths that override authority, installer path injection, unsafe archive construction, marketplace/plugin manifest confusion, and validation bypasses.

Supported versions are the latest minor release and the current main branch.

## Response timelines

We aim to acknowledge reports within 3 business days, provide an assessment within 10 business days, and ship or document a fix for confirmed issues within 90 days.

## Verifying a release

Each release attaches `agentic-software-engineering.zip` and `agentic-software-engineering.zip.sha256`. Verify before use:

```bash
shasum -a 256 -c agentic-software-engineering.zip.sha256   # sha256sum -c on Linux
```

The checksum guards against corruption and mismatched downloads; it is published alongside the archive, so also confirm the release comes from the expected repository. Release builds run from tagged commits in GitHub Actions with pinned action versions.

## Repository safeguards

`scripts/check_repo.py` rejects symlinks, unexpected executable files, oversized files, likely secrets, absolute home-directory paths, and skill links that escape their skill directory. The packager refuses symlinks and paths outside the plugin.
