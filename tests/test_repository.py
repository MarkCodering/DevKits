from __future__ import annotations

import os
import hashlib
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch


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
            expected = {p.relative_to(package_plugin.PLUGIN).as_posix()
                        for p in package_plugin.collect(package_plugin.PLUGIN)}
            self.assertEqual(names, expected)
            self.assertEqual(len(archive.namelist()), len(names))
            self.assertIsNone(archive.testzip())
            for name in names:
                self.assertEqual(archive.read(name), (package_plugin.PLUGIN / name).read_bytes())
        self.assertIn(".codex-plugin/plugin.json", names)
        skill_files = {n for n in names if n.startswith("skills/") and n.endswith("/SKILL.md")}
        self.assertEqual(len(skill_files), 11)
        self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))
        # Only plugin-relative paths: nothing from outside the plugin directory.
        self.assertTrue(all(n.startswith((".codex-plugin/", "skills/", "assets/")) for n in names), names)

    def test_checksum_matches_archive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.zip"
            package_plugin.build(package_plugin.PLUGIN, out)
            recorded = out.with_name("out.zip.sha256").read_text().split()[0]
            self.assertEqual(recorded, hashlib.sha256(out.read_bytes()).hexdigest())
            self.assertEqual(out.with_name("out.zip.sha256").read_text(), f"{recorded}  out.zip\n")

    def test_package_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "one.zip", Path(tmp) / "two.zip"
            package_plugin.build(package_plugin.PLUGIN, first)
            package_plugin.build(package_plugin.PLUGIN, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_packager_rejects_symlinks_even_in_skipped_paths(self) -> None:
        for name in ("link.pyc", ".DS_Store", "__pycache__", "directory", "dangling"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                plugin = Path(tmp) / "plugin"
                plugin.mkdir()
                target = Path(tmp) / "outside"
                if name != "dangling":
                    target.mkdir()
                    (target / "private.txt").write_text("outside")
                (plugin / name).symlink_to(target)
                output = Path(tmp) / "out.zip"
                with self.assertRaises(ValueError):
                    package_plugin.build(plugin, output)
                self.assertFalse(output.exists())
                self.assertFalse(output.with_suffix(".zip.sha256").exists())

    def test_packager_rejects_symlink_plugin_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "outside").mkdir()
            (root / "outside" / "private.txt").write_text("outside")
            (root / "plugin").symlink_to(root / "outside")
            with self.assertRaises(ValueError):
                package_plugin.collect(root / "plugin")

    def test_packager_skips_build_artifacts_but_preserves_source(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp) / "plugin"
            (plugin / "__pycache__").mkdir(parents=True)
            for name in (".DS_Store", "cached.pyc", "cached.pyo", "__pycache__/cached", "source.md"):
                (plugin / name).write_text("contents")
            self.assertEqual(package_plugin.collect(plugin), [plugin / "source.md"])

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

    def test_executable_non_script_in_scripts_rejected(self) -> None:
        def setup(r: Path) -> None:
            (r / "scripts").mkdir()
            f = r / "scripts" / "notes.md"
            f.write_text("documentation")
            f.chmod(0o755)
        self.assertTrue(any("executable" in e for e in self.scan(setup)))

    def test_secret_detected(self) -> None:
        key = "AKIA" + "ABCDEFGHIJKLMNOP"
        self.assertTrue(any("AWS" in e for e in self.scan(lambda r: (r / "a.md").write_text(key))))

    def test_home_path_detected(self) -> None:
        for prefix in ("Users", "home"):
            for suffix in ("/project", ""):
                with self.subTest(prefix=prefix, suffix=suffix):
                    path = "/" + prefix + "/someone" + suffix
                    self.assertTrue(any("home-directory" in e for e in self.scan(lambda r: (r / "a.md").write_text(path))))

    def test_each_secret_pattern_is_detected_without_leaking_value(self) -> None:
        samples = {
            "private key block": "-----BEGIN " + "RSA PRIVATE KEY-----",
            "AWS access key id": "ASIA" + "A" * 16,
            "GitHub token": "ghp_" + "a" * 36,
            "API-style secret key": "sk-" + "a" * 24,
            "Slack token": "xoxb-" + "a" * 15,
        }
        for label, secret in samples.items():
            with self.subTest(label=label):
                errors = self.scan(lambda r: (r / "a.md").write_text(secret))
                self.assertTrue(any(label in e for e in errors), errors)
                self.assertNotIn(secret, "\n".join(errors))

    def test_scan_under_directory_named_dist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "dist" / "checkout"
            root.mkdir(parents=True)
            (root / "link").symlink_to(root / "missing")
            with patch.object(check_repo, "ROOT", root):
                errors: list[str] = []
                check_repo.scan_tree(errors)
            self.assertTrue(any("symlink" in e for e in errors), errors)

    def test_reference_links_stay_inside_skill(self) -> None:
        for target in ("../../../outside.md", "%2e%2e/%2e%2e/%2e%2e/outside.md"):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                skill = root / "skills" / "demo"
                (skill / "agents").mkdir(parents=True)
                (skill / "references").mkdir()
                (root / "outside.md").write_text("outside")
                (skill / "SKILL.md").write_text(
                    "---\nname: demo\ndescription: " + "Use this " * 12 + "\n---\n[x](references/r.md)\n"
                )
                (skill / "agents" / "openai.yaml").write_text("prompt: $demo")
                (skill / "references" / "r.md").write_text(f"[escape]({target})")
                with patch.object(check_repo, "ROOT", root):
                    errors: list[str] = []
                    check_repo.validate_skill(skill, errors)
                self.assertTrue(any("escapes" in e for e in errors), errors)

    def test_repository_links_cannot_escape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            root.mkdir()
            (Path(tmp) / "outside.md").write_text("outside")
            (root / "README.md").write_text("[escape](../outside.md)")
            with patch.object(check_repo, "ROOT", root):
                errors: list[str] = []
                check_repo.scan_tree(errors)
            self.assertTrue(any("escapes" in e for e in errors), errors)

    def test_local_link_formats_remain_supported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target file.md").write_text("target")
            page = root / "README.md"
            page.write_text('[a](target%20file.md#section)\n[b](<target file.md>)\n'
                            '[c](target%20file.md "title")\n[d](#anchor)\n'
                            '[e](https://example.com/path)\n[f](mailto:maintainer@example.com)\n')
            with patch.object(check_repo, "ROOT", root):
                errors: list[str] = []
                check_repo.validate_links(page, root, errors)
            self.assertEqual(errors, [])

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

    def run_install(self, *args: str, stub: bool = True, python: bool = True,
                    stub_body: str = "", install: str | None = None):
        with tempfile.TemporaryDirectory() as tmp:
            bindir = Path(tmp)
            log = bindir / "calls.log"
            for tool in ("bash", "dirname", "cat", *(('python3',) if python else ())):
                found = shutil.which(tool)
                if found:
                    (bindir / tool).symlink_to(found)
            if stub:
                codex = bindir / "codex"
                codex.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$DEVKITS_TEST_LOG"\n' + stub_body)
                codex.chmod(0o755)
            env = {"PATH": str(bindir), "DEVKITS_TEST_LOG": str(log), "PYTHONDONTWRITEBYTECODE": "1"}
            result = subprocess.run(
                ["/bin/bash", install or self.INSTALL, *args], env=env, text=True, capture_output=True, check=False,
            )
            calls = log.read_text() if log.exists() else ""
            return result, calls

    def test_help(self) -> None:
        result, _ = self.run_install("--help", stub=False, python=False)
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

    def test_install_validates_before_calling_codex(self) -> None:
        result, calls = self.run_install()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Repository valid", result.stdout)
        self.assertIn("plugin add", calls)

    def test_validation_failure_stops_install(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            checkout = Path(tmp)
            shutil.copytree(ROOT / "scripts", checkout / "scripts")
            (checkout / "scripts" / "check_repo.py").write_text("raise SystemExit(7)\n")
            result, calls = self.run_install(install=str(checkout / "scripts" / "install.sh"))
            self.assertEqual(result.returncode, 7, result.stdout + result.stderr)
            self.assertEqual(calls, "")

    def test_missing_codex(self) -> None:
        result, _ = self.run_install("--no-validate", stub=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Codex CLI", result.stderr)
        self.assertIn("README.md", result.stderr)

    def test_missing_python3(self) -> None:
        result, calls = self.run_install(python=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("python3 is required", result.stderr)
        self.assertEqual(calls, "")

    def test_no_validate_does_not_require_python(self) -> None:
        result, calls = self.run_install("--no-validate", python=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("plugin add", calls)

    def test_uninstall_does_not_require_python(self) -> None:
        result, _ = self.run_install("--uninstall", python=False)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_uninstall_dry_run_changes_nothing(self) -> None:
        result, calls = self.run_install("--uninstall", "--dry-run", python=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(calls, "")

    def test_marketplace_error_stops_install(self) -> None:
        result, calls = self.run_install("--no-validate", stub_body='case "$*" in\n  "plugin marketplace add "*) exit 9 ;;\nesac\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("plugin add ", calls)

    def test_registered_marketplace_does_not_mask_registration_error(self) -> None:
        result, calls = self.run_install("--no-validate", stub_body=(
            'case "$*" in\n  "plugin marketplace add "*) exit 9 ;;\n'
            '  "plugin marketplace list") printf "%s\\n" "agentic-software-engineering" ;;\nesac\n'
        ))
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("plugin add ", calls)

    def test_plugin_error_is_reported(self) -> None:
        result, _ = self.run_install("--no-validate", stub_body='case "$*" in\n  "plugin add "*) exit 9 ;;\nesac\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Installed ", result.stdout)

    def test_uninstall_errors_are_reported(self) -> None:
        for command in ("plugin remove ", "plugin marketplace remove "):
            with self.subTest(command=command):
                result, _ = self.run_install("--uninstall", stub_body=f'case "$*" in\n  "{command}"*) exit 9 ;;\nesac\n')
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Uninstalled ", result.stdout)

    def test_install_from_checkout_with_spaces(self) -> None:
        with tempfile.TemporaryDirectory(prefix="devkits checkout ") as tmp:
            checkout = Path(tmp)
            shutil.copytree(ROOT / "scripts", checkout / "scripts")
            body = 'case "$*" in\n  "plugin marketplace add "*) [ "$#" -eq 4 ] || exit 9 ;;\nesac\n'
            result, calls = self.run_install("--no-validate", install=str(checkout / "scripts" / "install.sh"), stub_body=body)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(str(checkout), calls)


class ValidateScriptTests(unittest.TestCase):
    def run_validate(self, validator: str | None = None):
        env = os.environ.copy()
        env.pop("SKILL_VALIDATOR", None)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if validator is not None:
            env["SKILL_VALIDATOR"] = validator
        return subprocess.run(["/bin/bash", str(ROOT / "scripts" / "validate.sh")],
                              env=env, text=True, capture_output=True, check=False)

    def test_optional_validator_skip_is_visible(self) -> None:
        result = self.run_validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("skipping optional", result.stdout)

    def test_invalid_optional_validator_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_validate(str(Path(tmp) / "missing.py"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILL_VALIDATOR is set but not a file", result.stderr)

    def test_optional_validator_runs_for_all_skills_and_propagates_failure(self) -> None:
        with tempfile.TemporaryDirectory(prefix="skill validator ") as tmp:
            validator = Path(tmp) / "validator.py"
            validator.write_text("import sys\nprint('validated: ' + sys.argv[1])\n")
            result = self.run_validate(str(validator))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(result.stdout.count("validated: "), 11)
            validator.write_text("raise SystemExit(7)\n")
            result = self.run_validate(str(validator))
            self.assertEqual(result.returncode, 7, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
