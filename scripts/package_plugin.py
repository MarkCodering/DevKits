#!/usr/bin/env python3
"""Create a deterministic plugin zip without local build artifacts."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "agentic-software-engineering"
OUTPUT = ROOT / "dist" / "agentic-software-engineering.zip"
SKIP_PARTS = {"__pycache__", ".DS_Store"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    files = [
        path
        for path in PLUGIN.rglob("*")
        if path.is_file()
        and not any(part in SKIP_PARTS for part in path.parts)
        and path.suffix not in SKIP_SUFFIXES
    ]
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(files):
            relative = path.relative_to(PLUGIN)
            info = zipfile.ZipInfo(str(relative), date_time=(2026, 8, 15, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Packaged {len(files)} files: {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
