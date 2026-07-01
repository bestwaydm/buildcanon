#!/usr/bin/env python3
"""Install the BuildCanon Agent Skill without third-party dependencies."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

TARGETS = {
    "claude-user": Path.home() / ".claude" / "skills" / "buildcanon",
    "codex-user": Path.home() / ".agents" / "skills" / "buildcanon",
}


def project_target(kind: str, cwd: Path) -> Path:
    if kind == "claude-project":
        return cwd / ".claude" / "skills" / "buildcanon"
    if kind == "codex-project":
        return cwd / ".agents" / "skills" / "buildcanon"
    raise ValueError(kind)


def copy_skill(source: Path, destination: Path, force: bool, dry_run: bool) -> None:
    if destination.exists() and not force:
        raise SystemExit(f"Destination already exists: {destination}\nUse --force to replace it.")

    print(f"Source:      {source}")
    print(f"Destination: {destination}")
    if dry_run:
        print("Dry run: no files changed.")
        return

    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination)
    print("BuildCanon installed successfully.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install BuildCanon for an Agent Skills client.")
    parser.add_argument(
        "--target",
        required=True,
        choices=["claude-user", "claude-project", "codex-user", "codex-project", "generic"],
    )
    parser.add_argument("--path", help="Destination parent or final buildcanon directory for --target generic")
    parser.add_argument("--project", default=".", help="Project directory for project-scoped targets")
    parser.add_argument("--force", action="store_true", help="Replace an existing installation")
    parser.add_argument("--dry-run", action="store_true", help="Print the operation without changing files")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    source = repo_root / "buildcanon"
    if not (source / "SKILL.md").is_file():
        raise SystemExit(f"BuildCanon skill not found at {source}")

    if args.target in TARGETS:
        destination = TARGETS[args.target]
    elif args.target in {"claude-project", "codex-project"}:
        destination = project_target(args.target, Path(args.project).resolve())
    else:
        if not args.path:
            parser.error("--path is required with --target generic")
        supplied = Path(args.path).expanduser().resolve()
        destination = supplied if supplied.name == "buildcanon" else supplied / "buildcanon"

    copy_skill(source, destination, args.force, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
