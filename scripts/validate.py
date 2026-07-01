#!/usr/bin/env python3
"""Validate the BuildCanon repository and portable skill package."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "buildcanon" / "SKILL.md"
REQUIRED = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "ROADMAP.md",
    "buildcanon/SKILL.md",
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def validate_links(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for raw in LINK_RE.findall(text):
        target = raw.split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(f"{path.relative_to(ROOT)} links outside the repository: {raw}", errors)
            continue
        if not resolved.exists():
            fail(f"Broken local link in {path.relative_to(ROOT)}: {raw}", errors)


def main() -> int:
    errors: list[str] = []

    for relative in REQUIRED:
        if not (ROOT / relative).exists():
            fail(f"Missing required file: {relative}", errors)

    if SKILL.is_file():
        text = SKILL.read_text(encoding="utf-8")
        metadata = frontmatter(text)
        name = metadata.get("name", "")
        description = metadata.get("description", "")
        if name != SKILL.parent.name:
            fail(f"Skill name '{name}' must match directory '{SKILL.parent.name}'", errors)
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            fail("Skill name must contain lowercase letters, numbers, and single hyphens only", errors)
        if not description or len(description) > 1024:
            fail("Skill description must contain 1-1024 characters", errors)
        if len(text.splitlines()) > 500:
            fail("buildcanon/SKILL.md exceeds the 500-line progressive-disclosure limit", errors)

    for path in ROOT.rglob("*.md"):
        if any(part in {"dist", ".git"} for part in path.parts):
            continue
        validate_links(path, errors)
        if "\t" in path.read_text(encoding="utf-8"):
            fail(f"Tab character found in Markdown: {path.relative_to(ROOT)}", errors)

    for relative in ["scripts/install.py", "scripts/validate.py", "scripts/package.py", "scripts/configure.py", "install.sh", "buildcanon/scripts/preflight.py"]:
        path = ROOT / relative
        if path.is_file() and relative.endswith((".py", ".sh")) and os.name != "nt":
            if not os.access(path, os.X_OK):
                fail(f"Script is not executable: {relative}", errors)

    if errors:
        print("BuildCanon validation failed:\n")
        for error in errors:
            print(f"- {error}")
        return 1

    markdown_count = sum(1 for _ in ROOT.rglob("*.md"))
    print(f"BuildCanon validation passed: {markdown_count} Markdown files checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
