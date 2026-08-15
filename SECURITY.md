# Security policy

## Reporting

Do not open a public issue for a vulnerability that could expose secrets, enable unsafe tool execution, bypass authority boundaries, or compromise generated release artifacts. Contact the repository maintainers privately through the hosting platform's security advisory feature.

Include the affected version, reproduction conditions, impact, and the smallest safe evidence package. Do not include live credentials or sensitive customer data.

## Scope

The repository contains instruction and packaging code. Security issues include prompt-injection paths that override authority, installer path injection, unsafe archive construction, marketplace/plugin manifest confusion, and validation bypasses.

Supported versions are the latest minor release and the current main branch.
