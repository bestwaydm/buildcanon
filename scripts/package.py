#!/usr/bin/env python3
"""Create a clean BuildCanon skill archive."""

from __future__ import annotations

import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "buildcanon"
DIST = ROOT / "dist"


def version() -> str:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    match = re.search(r'^\s+version:\s*["\']?([^"\'\n]+)', text, re.MULTILINE)
    if not match:
        raise SystemExit("Version not found in buildcanon/SKILL.md")
    return match.group(1).strip()


def main() -> int:
    DIST.mkdir(exist_ok=True)
    output = DIST / f"buildcanon-skill-v{version()}.zip"
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(SKILL.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, Path("buildcanon") / path.relative_to(SKILL))
        archive.write(ROOT / "LICENSE", "LICENSE")
    print(f"Created {output.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
