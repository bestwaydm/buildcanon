#!/usr/bin/env python3
"""Small, dependency-free preflight helper for BuildCanon-driven repositories."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def run(command: list[str], cwd: Path) -> dict[str, object]:
    executable = shutil.which(command[0])
    if not executable:
        return {"command": " ".join(command), "status": "blocked", "reason": f"{command[0]} not found"}
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True)
    return {
        "command": " ".join(command),
        "status": "passed" if result.returncode == 0 else "failed",
        "exit_code": result.returncode,
        "stdout": result.stdout[-4000:],
        "stderr": result.stderr[-4000:],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run explicit project checks and emit evidence JSON.")
    parser.add_argument("--cwd", default=".", help="Project directory")
    parser.add_argument("commands", nargs="*", help="Commands separated by ::, for example: npm test :: npm run build")
    args = parser.parse_args()
    cwd = Path(args.cwd).resolve()

    groups: list[list[str]] = []
    current: list[str] = []
    for token in args.commands:
        if token == "::":
            if current:
                groups.append(current)
                current = []
        else:
            current.append(token)
    if current:
        groups.append(current)

    if not groups:
        print(json.dumps({"status": "not-run", "reason": "No commands supplied"}, indent=2))
        return 0

    results = [run(command, cwd) for command in groups]
    print(json.dumps({"cwd": str(cwd), "results": results}, indent=2))
    return 1 if any(item["status"] == "failed" for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
