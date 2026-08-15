#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MARKETPLACE_NAME="agentic-software-engineering"
PLUGIN_NAME="agentic-software-engineering"

if ! command -v codex >/dev/null 2>&1; then
  echo "Codex CLI was not found on PATH." >&2
  exit 1
fi

"$PROJECT_ROOT/scripts/validate.sh"
codex plugin marketplace add "$PROJECT_ROOT"
codex plugin add "$PLUGIN_NAME@$MARKETPLACE_NAME"

echo "Installed $PLUGIN_NAME. Start a new Codex task to load the skills."
