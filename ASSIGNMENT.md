# DaisyRec Function-Extension Assignment

## Goal

Extend the DaisyRec `dev`-based course repository with one useful capability.
The extension must fit the existing framework, preserve the original workflow,
include focused tests, and be demonstrated by a reproducible small experiment.

Assessment focuses on a coherent framework contribution rather than the highest
recommendation score.

## Choose one extension

Choose one track: Splitter, Sampler, Metric, Loss, Model, Dataset/Loader,
Configuration, or another clearly scoped DaisyRec extension. Keep the work small
enough to implement, test, and explain in one pull request.

## Student workflow

1. Fork `daisyrec-course-2026/daisyrec-course-base`.
2. Clone the fork, add the course repository as `upstream`, and run
   `bash scripts/run_smoke_test.sh` before editing.
3. Create a feature branch. The suggested name is
   `assignment/<track>-<short-name>`; this format is not machine-enforced.
4. Implement the extension, replace the starter test in
   `tests/test_extension.py`, and complete `REPORT.md`.
5. Put the exact small-experiment command in `experiments/run_extension.sh`.
6. Run `bash scripts/validate_submission.sh` locally.
7. Open one PR to the course repository and write your Student ID in the PR
   template.
8. Continue pushing fixes to that same PR until `PR Check` is green.

Student IDs are intentionally collected in the PR body and are therefore
public. Do not include passwords, tokens, private keys, grades, or generated
result files in the repository or PR.

## Required submission contents

- An integrated implementation under `daisy/` and any required configuration.
- At least one meaningful extension-specific test in
  `tests/test_extension.py`.
- A reproducible MovieLens-100K experiment in
  `experiments/run_extension.sh`.
- A completed `REPORT.md` containing design, integration, tests, results,
  limitations, and attribution.
- One assignment PR with a Student ID in its body and a green `PR Check`.

## Course-managed files

Student PRs must not modify `.github/workflows/` or bundled `data/`. Other files
may be changed when the extension requires it; keep every change relevant to the
submitted capability.

## Experiment requirement

Use MovieLens-100K for the required small experiment. Record the exact command,
environment, seed, preprocessing, split, sampling, model, loss, Top-K, candidate
count, baseline result, extension result, and at least two limitations. Larger
experiments are optional.

## Deadline and grading

Submit the PR before the announced deadline and do not push further changes
after it. The teaching team grades the latest PR state available at the
deadline, records the result in its grade sheet, and normally closes rather than
merges assignment PRs.

## Academic integrity

The submitted design, implementation, tests, experiment, report, and Git
history must be the student's own work. Cite all external code and ideas in
`REPORT.md`.
