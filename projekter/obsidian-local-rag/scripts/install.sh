#!/bin/sh
# Mac og Linux: installerer i .venv og opretter .env
set -e
cd "$(dirname "$0")/.."
PY="${1:-python3}"
"$PY" -c 'import sys; assert sys.version_info >= (3,10), "Brug Python 3.10 eller nyere"'
[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/python -m pip install --upgrade pip --quiet
.venv/bin/python -m pip install -r requirements.txt
[ -f .env ] || { cp .env.example .env; echo "Oprettet .env. Ret VAULT_PATH og DATA_DIR med: open -e .env"; }
echo "Installationen er færdig."
