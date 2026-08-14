#!/usr/bin/env bash
set -euo pipefail

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"

echo "REPLACE_WITH_EXTENSION_EXPERIMENT: add the approved extension command." >&2
python test.py --algo_name mostpop --gpu "" --topk 10 --cand_num 100 --num_workers 0
