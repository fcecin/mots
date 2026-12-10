#!/usr/bin/env bash
# Installer for mots (Mirror of the Self). Requires Python 3; no third-party packages.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 "$ROOT/skills/mots/scripts/install.py" "$@"
