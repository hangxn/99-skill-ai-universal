#!/usr/bin/env bash
# Installer 99 Skill AI untuk Linux/macOS. Semua opsi diteruskan ke pasang.py.
set -euo pipefail
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
  exec python3 pasang.py "$@"
else
  echo "Python 3 tidak ditemukan. Pasang Python 3 dulu, lalu jalankan lagi." >&2
  exit 1
fi
