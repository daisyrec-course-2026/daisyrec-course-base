#!/usr/bin/env bash
set -euo pipefail

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"

export CUDA_VISIBLE_DEVICES=""
python test.py \
  --algo_name mostpop \
  --gpu "" \
  --topk 10 \
  --cand_num 100 \
  --num_workers 0

DAISY_RESULT="res/ml-100k/10filter/tsbr/BPR_mostpop_with_0uniform_kpi_results.csv"
test -s "$DAISY_RESULT"
python scripts/check_result.py "$DAISY_RESULT"
echo "MostPop smoke test passed: $DAISY_RESULT"
