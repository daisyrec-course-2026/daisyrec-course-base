# DaisyRec Extension Report

GitHub username: KaiDF (course workflow simulation)
Extension track and name: Metric — Recommendation Novelty

## Problem

DaisyRec reports ranking accuracy and several beyond-accuracy metrics, but it
does not quantify whether recommendation lists favor common or rare items.

## Design

The new `novelty` metric computes the mean self-information of recommended
items: `-log2(popularity)`. Item popularity is the fraction of users who
interacted with an item. A larger value therefore means the list contains less
common items. Zero popularity is clipped to the smallest positive float so the
result remains finite.

## Integration

`--metrics` accepts a JSON list in `parser.py`. When novelty is selected,
`Preprocessor` calculates item popularity, `test.py` puts it in the runtime
configuration, and `Metric.run` dispatches to `Novelty`. The registry exposes
the output name `Novelty` in the result table.

## Tests

The tests verify the self-information calculation, metric dispatch, and JSON
CLI parsing.

```bash
python -m pytest -q tests/test_extension.py
```

## Experiment

Run `bash experiments/run_extension.sh` with Python 3.10 and the locked CPU
environment. It uses seed 2022, MovieLens-100K, 10-core filtering, timestamp
ratio splitting, uniform candidate sampling, MostPop, Top-K 10, and 100
candidates.

## Results

| Metric | Result |
|---|---:|
| Recall@10 | 0.2076 |
| NDCG@10 | 0.8509 |
| Novelty@10 | 1.5369 |

The comparison demonstrates that novelty can be reported alongside the
existing accuracy metrics without changing model training or ranking.

## Limitations

Popularity is estimated only from the current processed dataset, so values are
not comparable across datasets or preprocessing choices. The aggregate mean
also hides user-level variation. A next step is to report the distribution of
per-user novelty.

## References and Attribution

The self-information definition follows the standard information-content
interpretation `-log2(p)`. The implementation and tests were written for this
course workflow simulation.
