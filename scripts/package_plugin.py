#!/usr/bin/env python3
"""Create a deterministic plugin zip and SHA-256 checksum without build artifacts."""

from __future__ import annotations

import hashlib
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "agentic-software-engineering"
OUTPUT = ROOT / "dist" / "agentic-software-engineering.zip"
SKIP_PARTS = {"__pycache__", ".DS_Store"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def collect(plugin: Path) -> list[Path]:
    """Return plugin files; raise ValueError on symlinks or paths leaving the plugin."""
    if plugin.is_symlink():
        raise ValueError("symlink not allowed as plugin root")
    base = plugin.resolve()
    files: list[Path] = []
    for path in plugin.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"symlink not allowed in plugin: {path.relative_to(plugin)}")
        if any(part in SKIP_PARTS for part in path.relative_to(plugin).parts) or path.suffix in SKIP_SUFFIXES:
            continue
        if not path.is_file():
            continue
        if not path.resolve().is_relative_to(base):
            raise ValueError(f"path escapes plugin: {path}")
        files.append(path)
    return sorted(files)


def build(plugin: Path = PLUGIN, output: Path = OUTPUT) -> list[Path]:
    files = collect(plugin)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(plugin)
            info = zipfile.ZipInfo(relative.as_posix(), date_time=(2026, 8, 15, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="utf-8")
    return files


def main() -> int:
    try:
        files = build()
    except ValueError as error:
        print(f"Packaging refused: {error}", file=sys.stderr)
        return 1
    print(f"Packaged {len(files)} files: {OUTPUT}")
    print(f"Checksum: {OUTPUT}.sha256")
    return 0


if __name__ == "__main__":
    sys.exit(main())
