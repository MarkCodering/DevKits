#!/usr/bin/env bash
# Install, update, or uninstall the Agentic Software Engineering Codex plugin.
set -euo pipefail
umask 077

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MARKETPLACE_NAME="agentic-software-engineering"
PLUGIN_NAME="agentic-software-engineering"
SELECTOR="$PLUGIN_NAME@$MARKETPLACE_NAME"

ACTION="install"
DRY_RUN=0
VALIDATE=1

usage() {
  cat <<USAGE
Usage: scripts/install.sh [--dry-run] [--no-validate] [--uninstall] [--help]

Registers this checkout as a local Codex marketplace and installs
$PLUGIN_NAME. Safe to re-run; re-running updates the install.

Options:
  --uninstall    Remove the plugin and the marketplace registration.
  --dry-run      Print the commands that would run without changing anything.
  --no-validate  Skip repository validation before installing.
  -h, --help     Show this help.

Requirements: python3 and the Codex CLI (https://github.com/openai/codex).
Without the Codex CLI, see "Manual install" in README.md.
USAGE
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --uninstall) ACTION="uninstall" ;;
    --dry-run) DRY_RUN=1 ;;
    --no-validate) VALIDATE=0 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

if ! command -v codex >/dev/null 2>&1; then
  echo "Error: the Codex CLI was not found on PATH." >&2
  echo "Install it from https://github.com/openai/codex, or use the manual zip install described in README.md." >&2
  exit 1
fi

if [[ "$ACTION" == "uninstall" ]]; then
  # Each step tolerates "not installed" so uninstall is idempotent.
  run codex plugin remove "$SELECTOR" || echo "Note: plugin was not installed or could not be removed."
  run codex plugin marketplace remove "$MARKETPLACE_NAME" || echo "Note: marketplace was not registered or could not be removed."
  echo "Uninstalled $PLUGIN_NAME."
  exit 0
fi

if [[ "$VALIDATE" -eq 1 ]]; then
  if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 is required for validation. Install Python 3.9+ or pass --no-validate." >&2
    exit 1
  fi
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] $PROJECT_ROOT/scripts/validate.sh"
  else
    "$PROJECT_ROOT/scripts/validate.sh"
  fi
fi

# Re-adding an existing marketplace may fail; that is fine if it is registered.
if ! run codex plugin marketplace add "$PROJECT_ROOT"; then
  if codex plugin marketplace list 2>/dev/null | grep -Fq "$MARKETPLACE_NAME"; then
    echo "Note: marketplace already registered; continuing."
  else
    echo "Error: could not register the marketplace." >&2
    exit 1
  fi
fi
run codex plugin add "$SELECTOR"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "Dry run complete; nothing was changed."
else
  echo "Installed $PLUGIN_NAME. Start a new Codex task to load the skills."
fi
