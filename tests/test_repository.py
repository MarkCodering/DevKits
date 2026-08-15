from __future__ import annotations

import subprocess
import sys
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_repository_validator(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_repo.py")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_package_contains_manifest_and_all_skills(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "package_plugin.py")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        archive_path = ROOT / "dist" / "agentic-software-engineering.zip"
        with zipfile.ZipFile(archive_path) as archive:
            names = set(archive.namelist())
        self.assertIn(".codex-plugin/plugin.json", names)
        skill_files = {name for name in names if name.startswith("skills/") and name.endswith("/SKILL.md")}
        self.assertEqual(len(skill_files), 11)
        self.assertFalse(any("__pycache__" in name or name.endswith(".pyc") for name in names))


if __name__ == "__main__":
    unittest.main()
