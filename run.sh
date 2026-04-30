#!/bin/bash
# ──────────────────────────────────────────────
# FSBO Scraper — Launch Script
# ──────────────────────────────────────────────
# This script activates the virtual environment and runs the app.
# Usage: ./run.sh

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/venv/bin/python3"

if [ ! -f "$VENV_PYTHON" ]; then
    echo "❌ Virtual environment not found!"
    echo "   Please create it first:"
    echo "   /home/linuxbrew/.linuxbrew/bin/python3 -m venv venv --system-site-packages"
    echo "   ./venv/bin/pip install -r requirements.txt setuptools"
    exit 1
fi

echo "🏠 Starting FSBO Scraper..."
exec "$VENV_PYTHON" "$SCRIPT_DIR/main.py" "$@"
