# DaisyRec Function-Extension Assignment

## Goal

Extend the provided DaisyRec `dev`-based course repository with one approved,
useful capability. The extension must fit the existing framework, preserve the
original workflow, include focused tests, and be demonstrated by a reproducible
small experiment.

This is a function-extension assignment, not a framework rewrite and not a
competition for the best recommendation score.

## Choose one extension

Choose one approved track: Splitter, Sampler, Metric, Loss, Model,
Dataset/Loader, Configuration, or an instructor-approved alternative. Obtain
topic approval through the LMS or the course form before implementation. Do not
open a separate GitHub proposal issue.

## Student workflow

1. Fork `daisyrec-course-2026/daisyrec-course-base`.
2. Clone the fork, add the course repository as `upstream`, and run
   `bash scripts/run_smoke_test.sh` before editing.
3. Create one branch named `assignment/<track>-<short-name>`.
4. Complete `extension.yaml`, implement the extension, replace the starter test
   in `tests/test_extension.py`, and complete `REPORT.md`.
5. Put the exact small-experiment command in `experiments/run_extension.sh`.
6. Run `bash scripts/validate_submission.sh` locally.
7. Open one Draft PR to the course repository using the provided PR template.
8. Continue pushing fixes to that same PR. Mark it ready for review only after
   Fast Check is green and the work is complete.

The public PR must not contain a student ID, grade, credential, or other private
information. The LMS privately records the student ID and GitHub username.

## Required submission contents

- Integrated implementation under `daisy/` and any required configuration.
- `extension.yaml` with the track, name, importable entry point, and experiment
  command.
- At least one meaningful extension-specific test in
  `tests/test_extension.py`.
- A reproducible MovieLens-100K experiment in
  `experiments/run_extension.sh`.
- A completed `REPORT.md` containing design, integration, tests, results,
  limitations, and attribution.
- One assignment PR whose Fast Check and Full Check are green.

## Files students must not change

Do not modify `.github/workflows/`, bundled `data/`, locked environment files,
course policy files, validators, or baseline tests. If an approved extension
genuinely requires such a change, contact the instructor before editing it.

## Experiment requirement

Use MovieLens-100K for the required small experiment. Record the exact command,
environment, seed, preprocessing, split, sampling, model, loss, Top-K, candidate
count, baseline result, extension result, and at least two limitations. Larger
experiments are optional.

## Deadline and grading revision

At the deadline, the teaching team records each PR number and its head commit
SHA. That SHA is the graded revision; later pushes do not change it. Assignment
PRs are normally closed after grading rather than merged. Grades are returned
through the LMS, not posted in the PR.

## Academic integrity

The submitted design, implementation, tests, experiment, report, and Git
history must be the student's own work. Cite all external code and ideas in
`REPORT.md`.
