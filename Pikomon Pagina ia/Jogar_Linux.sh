#!/usr/bin/env sh
# Pikomon terminal launcher for Linux.
set -eu

PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PACKAGE_PARENT=$(dirname -- "$PROJECT_DIR")
cd "$PACKAGE_PARENT"

if command -v python3 >/dev/null 2>&1; then
    PIKOMON_PYTHON=python3
elif command -v python >/dev/null 2>&1; then
    PIKOMON_PYTHON=python
else
    printf '%s\n' 'Python 3 was not found. Install Python 3 and try again.' >&2
    exit 127
fi

if ! "$PIKOMON_PYTHON" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)'; then
    printf '%s\n' 'Pikomon requires Python 3.7 or newer.' >&2
    exit 1
fi

if ! "$PIKOMON_PYTHON" -c 'import keyboard' >/dev/null 2>&1; then
    printf '%s\n' 'Missing Python dependency: keyboard.' >&2
    printf 'Install it with: %s -m pip install keyboard\n' "$PIKOMON_PYTHON" >&2
    exit 1
fi

exec "$PIKOMON_PYTHON" -X utf8 -m Pikomon.Backend.Main "$@"
