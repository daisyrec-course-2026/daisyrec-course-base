#!/usr/bin/env bash
set -euo pipefail

if ! command -v conda >/dev/null 2>&1; then
  echo "Conda was not found. Install Miniconda or Miniforge, then rerun this script." >&2
  exit 1
fi

DAISY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DAISY_ROOT"
conda env create -f environment.yml

echo "Environment created. Activate it with: conda activate daisyrec-course"
