#!/usr/bin/env bash
set -euo pipefail

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"

python scripts/validate_extension.py
python -m pytest -q
bash scripts/run_smoke_test.sh

echo "Submission validation passed. Push this branch and update your assignment PR."
