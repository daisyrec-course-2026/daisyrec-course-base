#!/usr/bin/env python3
from __future__ import annotations

import csv
import math
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_result.py RESULT.csv", file=sys.stderr)
        return 2

    result_path = Path(sys.argv[1])
    with result_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    expected_metrics = {"Recall", "MRR", "NDCG", "Hit Ratio", "Precision"}
    observed_metrics = {row["KPI@K"] for row in rows}
    if observed_metrics != expected_metrics:
        raise SystemExit(f"unexpected metrics: {sorted(observed_metrics)}")
    if "10" not in rows[0]:
        raise SystemExit("result does not contain the requested top-k column: 10")
    for row in rows:
        value = float(row["10"])
        if not math.isfinite(value):
            raise SystemExit(f"non-finite {row['KPI@K']}@10: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
