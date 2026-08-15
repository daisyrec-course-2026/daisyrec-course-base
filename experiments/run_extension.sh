#!/usr/bin/env bash
set -euo pipefail

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"

python test.py \
  --algo_name mostpop \
  --gpu "" \
  --topk 10 \
  --cand_num 100 \
  --num_workers 0 \
  --metrics '["recall","ndcg","novelty"]'
