#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$PROJECT_ROOT/scripts/check_repo.py"

SKILL_VALIDATOR="/Users/mark/.codex/skills/.system/skill-creator/scripts/quick_validate.py"
if [[ -f "$SKILL_VALIDATOR" ]]; then
  for skill_dir in "$PROJECT_ROOT/plugins/agentic-software-engineering/skills"/*; do
    python3 "$SKILL_VALIDATOR" "$skill_dir"
  done
fi

echo "All available validations passed."
