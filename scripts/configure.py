#!/usr/bin/env python3
"""Personalize repository links before publishing BuildCanon."""

from __future__ import annotations

import argparse
from pathlib import Path

TEXT_EXTENSIONS = {".md", ".html", ".yml", ".yaml", ".cff", ".txt"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Replace BuildCanon publishing placeholders.")
    parser.add_argument("--github-user", required=True, help="GitHub username or organization")
    parser.add_argument("--repo", default="buildcanon", help="Repository name")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    replacements = {
        "YOUR_USERNAME/buildcanon": f"{args.github_user}/{args.repo}",
        "YOUR_USERNAME": args.github_user,
    }
    changed: list[Path] = []

    for path in root.rglob("*"):
        if not path.is_file() or "dist" in path.parts or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        text = path.read_text(encoding="utf-8")
        updated = text
        for old, new in replacements.items():
            updated = updated.replace(old, new)
        if updated != text:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed.append(path.relative_to(root))

    if changed:
        print("Updated repository links:")
        for path in changed:
            print(f"- {path}")
    else:
        print("No publishing placeholders were found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
