#!/usr/bin/env bash
set -euo pipefail

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"

DAISY_GPU="${1:-}"
if [[ -z "$DAISY_GPU" ]]; then
  export CUDA_VISIBLE_DEVICES=""
fi

python test.py \
  --algo_name mf \
  --gpu "$DAISY_GPU" \
  --epochs 2 \
  --factors 16 \
  --topk 10 \
  --cand_num 100 \
  --num_workers 0

DAISY_RESULT="res/ml-100k/10filter/tsbr/BPR_mf_with_0uniform_kpi_results.csv"
test -s "$DAISY_RESULT"
python scripts/check_result.py "$DAISY_RESULT"
echo "MF baseline passed: $DAISY_RESULT"
