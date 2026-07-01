#!/usr/bin/env sh
set -eu
TARGET="${1:-codex-user}"
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 "$SCRIPT_DIR/scripts/install.py" --target "$TARGET"
