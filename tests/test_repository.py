from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_repo  # noqa: E402
import package_plugin  # noqa: E402


class RepositoryTests(unittest.TestCase):
    def test_repository_validator(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_repo.py")],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_package_contains_manifest_and_all_skills(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "package_plugin.py")],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        archive_path = ROOT / "dist" / "agentic-software-engineering.zip"
        with zipfile.ZipFile(archive_path) as archive:
            names = set(archive.namelist())
        self.assertIn(".codex-plugin/plugin.json", names)
        skill_files = {n for n in names if n.startswith("skills/") and n.endswith("/SKILL.md")}
        self.assertEqual(len(skill_files), 11)
        self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))
        # Only plugin-relative paths: nothing from outside the plugin directory.
        self.assertTrue(all(n.startswith((".codex-plugin/", "skills/", "assets/")) for n in names), names)

    def test_checksum_matches_archive(self) -> None:
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.zip"
            package_plugin.build(package_plugin.PLUGIN, out)
            recorded = out.with_name("out.zip.sha256").read_text().split()[0]
            self.assertEqual(recorded, hashlib.sha256(out.read_bytes()).hexdigest())

    def test_packager_rejects_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp) / "plugin"
            plugin.mkdir()
            (plugin / "a.txt").write_text("ok")
            outside = Path(tmp) / "secret.txt"
            outside.write_text("secret")
            (plugin / "link.txt").symlink_to(outside)
            with self.assertRaises(ValueError):
                package_plugin.collect(plugin)


class ScanTreeTests(unittest.TestCase):
    def scan(self, setup) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            setup(root)
            original = check_repo.ROOT
            check_repo.ROOT = root
            try:
                errors: list[str] = []
                check_repo.scan_tree(errors)
                return errors
            finally:
                check_repo.ROOT = original

    def test_clean_tree_passes(self) -> None:
        self.assertEqual(self.scan(lambda r: (r / "a.md").write_text("hello")), [])

    def test_symlink_rejected(self) -> None:
        def setup(r: Path) -> None:
            (r / "t.md").write_text("x")
            (r / "l.md").symlink_to(r / "t.md")
        self.assertTrue(any("symlink" in e for e in self.scan(setup)))

    def test_executable_outside_scripts_rejected(self) -> None:
        def setup(r: Path) -> None:
            f = r / "a.md"
            f.write_text("x")
            f.chmod(f.stat().st_mode | stat.S_IXUSR)
        self.assertTrue(any("executable" in e for e in self.scan(setup)))

    def test_executable_in_scripts_allowed(self) -> None:
        def setup(r: Path) -> None:
            (r / "scripts").mkdir()
            f = r / "scripts" / "x.sh"
            f.write_text("x")
            f.chmod(0o755)
        self.assertEqual(self.scan(setup), [])

    def test_secret_detected(self) -> None:
        key = "AKIA" + "ABCDEFGHIJKLMNOP"
        self.assertTrue(any("AWS" in e for e in self.scan(lambda r: (r / "a.md").write_text(key))))

    def test_home_path_detected(self) -> None:
        path = "/" + "Users" + "/someone/project"
        self.assertTrue(any("home-directory" in e for e in self.scan(lambda r: (r / "a.md").write_text(path))))

    def test_oversized_file_rejected(self) -> None:
        def setup(r: Path) -> None:
            (r / "big.md").write_bytes(b"a" * (check_repo.MAX_FILE_BYTES + 1))
        self.assertTrue(any("exceeds" in e for e in self.scan(setup)))

    def test_escaping_link_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "skills" / "demo"
            (skill / "agents").mkdir(parents=True)
            (skill / "references").mkdir()
            (root / "outside.md").write_text("x")
            (skill / "SKILL.md").write_text(
                "---\nname: demo\ndescription: " + "Use this " * 12 + "\n---\n[x](../../../outside.md)\n"
            )
            (skill / "agents" / "openai.yaml").write_text("prompt: $demo")
            (skill / "references" / "r.md").write_text("r")
            original = check_repo.ROOT
            check_repo.ROOT = root
            try:
                errors: list[str] = []
                check_repo.validate_skill(skill, errors)
            finally:
                check_repo.ROOT = original
            self.assertTrue(any("escapes" in e for e in errors), errors)


@unittest.skipUnless(shutil.which("bash"), "bash required")
class InstallScriptTests(unittest.TestCase):
    INSTALL = str(ROOT / "scripts" / "install.sh")

    def run_install(self, *args: str, path: str | None = None, stub: bool = True):
        with tempfile.TemporaryDirectory() as tmp:
            bindir = Path(tmp)
            log = bindir / "calls.log"
            if stub:
                codex = bindir / "codex"
                codex.write_text(f'#!/bin/sh\necho "$@" >> "{log}"\n')
                codex.chmod(0o755)
            env = {"PATH": path if path is not None else f"{bindir}:/usr/bin:/bin"}
            result = subprocess.run(
                ["/bin/bash", self.INSTALL, *args], env=env, text=True, capture_output=True, check=False,
            )
            calls = log.read_text() if log.exists() else ""
            return result, calls

    def test_help(self) -> None:
        result, _ = self.run_install("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("--dry-run", result.stdout)

    def test_unknown_option(self) -> None:
        result, _ = self.run_install("--bogus")
        self.assertEqual(result.returncode, 2)

    def test_dry_run_changes_nothing(self) -> None:
        result, calls = self.run_install("--dry-run")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(calls, "")
        self.assertIn("[dry-run]", result.stdout)

    def test_install_and_uninstall_call_codex(self) -> None:
        result, calls = self.run_install("--no-validate")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("plugin add agentic-software-engineering@agentic-software-engineering", calls)
        result, calls = self.run_install("--uninstall")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("plugin remove", calls)
        self.assertIn("marketplace remove", calls)

    def test_missing_codex(self) -> None:
        result, _ = self.run_install("--no-validate", path="/usr/bin:/bin", stub=False)
        if shutil.which("codex", path="/usr/bin:/bin"):
            self.skipTest("codex present in system path")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Codex CLI", result.stderr)

    def test_missing_python3(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bindir = Path(tmp)
            codex = bindir / "codex"
            codex.write_text("#!/bin/sh\nexit 0\n")
            codex.chmod(0o755)
            for tool in ("dirname", "cat"):
                found = shutil.which(tool)
                if found:
                    (bindir / tool).symlink_to(found)
            result = subprocess.run(
                ["/bin/bash", self.INSTALL], env={"PATH": str(bindir)}, text=True, capture_output=True, check=False,
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("python3 is required", result.stderr)


if __name__ == "__main__":
    unittest.main()
