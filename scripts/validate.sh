#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$PROJECT_ROOT/scripts/check_repo.py"

# Optional extra validation: set SKILL_VALIDATOR to a quick_validate.py path.
if [[ -n "${SKILL_VALIDATOR:-}" ]]; then
  if [[ ! -f "$SKILL_VALIDATOR" ]]; then
    echo "SKILL_VALIDATOR is set but not a file: $SKILL_VALIDATOR" >&2
    exit 1
  fi
  for skill_dir in "$PROJECT_ROOT/plugins/agentic-software-engineering/skills"/*; do
    python3 "$SKILL_VALIDATOR" "$skill_dir"
  done
else
  echo "Note: SKILL_VALIDATOR not set; skipping optional external skill validation."
fi

echo "All available validations passed."
