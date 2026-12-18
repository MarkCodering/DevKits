#!/usr/bin/env python3
"""Validate repository, plugin, marketplace, and skill invariants."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_NAME = "agentic-software-engineering"
PLUGIN = ROOT / "plugins" / PLUGIN_NAME
SKILLS = PLUGIN / "skills"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")
FORBIDDEN_NAMES = {".DS_Store", "__pycache__"}
MAX_FILE_BYTES = 1_000_000
SCRIPT_SUFFIXES = {".sh", ".py", ".ps1"}
SECRET_PATTERNS = {
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "AWS access key id": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "API-style secret key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "Slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),
}
# Built from fragments so this file does not flag itself.
HOME_PATH = re.compile(r"(?<![\w.])/(?:" + "Users" + "|" + "home" + r")/[A-Za-z0-9._-]+(?:/|\b)")
EXPECTED_SKILLS = {
    "trace-agentic-delivery",
    "write-target-contract",
    "design-agent-route",
    "run-bounded-implementation",
    "distill-context-capsule",
    "verify-agentic-delivery",
    "orchestrate-parallel-agents",
    "ready-repository-for-agents",
    "apply-delivery-playbook",
    "govern-agentic-release",
    "adopt-agentic-engineering",
}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        fail(errors, f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    values: dict[str, str] = {}
    keys: list[str] = []
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            fail(errors, f"{path.relative_to(ROOT)}: malformed frontmatter line {line!r}")
            continue
        key, value = line.split(":", 1)
        keys.append(key.strip())
        values[key.strip()] = value.strip()
    if keys != ["name", "description"]:
        fail(errors, f"{path.relative_to(ROOT)}: frontmatter keys must be name, description")
    return values


def validate_links(path: Path, boundary: Path, errors: list[str]) -> None:
    """Check local Markdown destinations against their skill or repository root."""
    for target in MARKDOWN_LINK.findall(path.read_text(encoding="utf-8")):
        destination = target.strip()
        if destination.startswith("<"):
            destination = destination.split(">", 1)[0][1:]
        else:
            destination = destination.split(maxsplit=1)[0] if destination else ""
        url = urlsplit(destination)
        if url.scheme in {"http", "https", "mailto"} or destination.startswith("#"):
            continue
        local = unquote(url.path).replace("\\", "/")
        linked = (path.parent / local).resolve()
        if url.scheme or url.netloc or not linked.is_relative_to(boundary.resolve()):
            fail(errors, f"{path.relative_to(ROOT)}: link escapes {boundary.name} directory {target}")
        elif not linked.exists():
            fail(errors, f"{path.relative_to(ROOT)}: broken link {target}")


def validate_skill(path: Path, errors: list[str]) -> None:
    skill_file = path / "SKILL.md"
    agent_file = path / "agents" / "openai.yaml"
    if not skill_file.is_file():
        fail(errors, f"{path.relative_to(ROOT)}: missing SKILL.md")
        return
    values = parse_frontmatter(skill_file, errors)
    if values.get("name") != path.name:
        fail(errors, f"{skill_file.relative_to(ROOT)}: name must match folder")
    description = values.get("description", "")
    if len(description) < 80 or "Use " not in description:
        fail(errors, f"{skill_file.relative_to(ROOT)}: description must explain behavior and triggers")
    text = skill_file.read_text(encoding="utf-8")
    if "TODO" in text or "[TODO:" in text:
        fail(errors, f"{skill_file.relative_to(ROOT)}: leftover placeholder")
    if len(text.splitlines()) > 500:
        fail(errors, f"{skill_file.relative_to(ROOT)}: exceeds 500 lines")
    if not agent_file.is_file():
        fail(errors, f"{path.relative_to(ROOT)}: missing agents/openai.yaml")
    else:
        agent_text = agent_file.read_text(encoding="utf-8")
        if f"${path.name}" not in agent_text:
            fail(errors, f"{agent_file.relative_to(ROOT)}: default prompt must name ${path.name}")
    for markdown in path.rglob("*.md"):
        validate_links(markdown, path, errors)
    references = list((path / "references").glob("*.md"))
    if not references:
        fail(errors, f"{path.relative_to(ROOT)}: expected at least one method reference")


def scan_tree(errors: list[str]) -> None:
    """Reject symlinks, stray executables, oversized files, secrets, and home paths."""
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in {".git", "dist"}:
            continue
        if path.is_symlink():
            fail(errors, f"symlink not allowed: {relative}")
            continue
        if not path.is_file():
            continue
        if path.stat().st_mode & 0o111 and not (
            relative.parts[0] == "scripts" and path.suffix in SCRIPT_SUFFIXES
        ):
            fail(errors, f"executable bit not allowed on non-script: {relative}")
        if path.stat().st_size > MAX_FILE_BYTES:
            fail(errors, f"file exceeds {MAX_FILE_BYTES} bytes: {relative}")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                fail(errors, f"possible {label} in {relative}")
        if HOME_PATH.search(text):
            fail(errors, f"absolute home-directory path in {relative}")
        if path.suffix.lower() == ".md" and not path.is_relative_to(SKILLS):
            validate_links(path, ROOT, errors)


def main() -> int:
    errors: list[str] = []
    scan_tree(errors)
    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    manifest_path = PLUGIN / ".codex-plugin" / "plugin.json"
    if not manifest_path.is_file():
        fail(errors, "missing plugin manifest")
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("name") != PLUGIN_NAME:
            fail(errors, "plugin manifest name does not match folder")
        if manifest.get("skills") != "./skills/":
            fail(errors, "plugin manifest must expose ./skills/")
        if not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?", manifest.get("version", "")):
            fail(errors, "plugin version is not semver")
        if "TODO" in manifest_path.read_text(encoding="utf-8"):
            fail(errors, "plugin manifest contains TODO")

    if not MARKETPLACE.is_file():
        fail(errors, "missing repo marketplace")
    else:
        market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
        entries = [p for p in market.get("plugins", []) if p.get("name") == PLUGIN_NAME]
        if len(entries) != 1:
            fail(errors, "marketplace must contain exactly one plugin entry")
        else:
            entry = entries[0]
            if entry.get("source", {}).get("path") != f"./plugins/{PLUGIN_NAME}":
                fail(errors, "marketplace source path is inconsistent")
            policy = entry.get("policy", {})
            if policy.get("installation") != "AVAILABLE" or policy.get("authentication") != "ON_INSTALL":
                fail(errors, "marketplace policy is incomplete")

    actual_skills = {p.name for p in SKILLS.iterdir() if p.is_dir()} if SKILLS.is_dir() else set()
    if actual_skills != EXPECTED_SKILLS:
        fail(errors, f"skill inventory mismatch: expected {sorted(EXPECTED_SKILLS)}, got {sorted(actual_skills)}")
    for name in sorted(actual_skills):
        validate_skill(SKILLS / name, errors)

    method_map = (ROOT / "docs" / "method-map.md").read_text(encoding="utf-8")
    for name in sorted(EXPECTED_SKILLS):
        if f"`{name}`" not in method_map:
            fail(errors, f"method map missing {name}")

    for path in ROOT.rglob("*"):
        if path.relative_to(ROOT).parts[0] in {".git", "dist"}:
            continue
        if path.name in FORBIDDEN_NAMES or path.suffix in {".pyc", ".pyo"}:
            fail(errors, f"forbidden generated artifact: {path.relative_to(ROOT)}")
        if path.is_file() and path.suffix.lower() == ".pdf":
            fail(errors, f"source PDF must not ship: {path.relative_to(ROOT)}")

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Repository valid: 1 plugin, {len(actual_skills)} skills, complete marketplace and method map.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
