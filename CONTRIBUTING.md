# Contributing an Assignment Extension

This repository receives course assignment PRs. Each student submits one
approved DaisyRec function extension through one PR. Assignment PRs are reviewed
and graded but normally not merged.

## Before coding

Obtain topic approval through the course LMS or form. The public repository is
not used for proposal issues. Never place a student ID, grade, email address, or
credential in a branch, commit, report, or PR.

## Fork and branch

```bash
git clone git@github.com:<github-username>/daisyrec-course-base.git
cd daisyrec-course-base
git remote add upstream git@github.com:daisyrec-course-2026/daisyrec-course-base.git
git switch -c assignment/<track>-<short-name>
bash scripts/run_smoke_test.sh
```

`origin` is the student's fork and `upstream` is the frozen course repository.
Do not work directly on `main`.

## Implement and validate

Keep the change focused on one extension. Complete `extension.yaml`, replace the
starter test, complete `REPORT.md`, and provide the experiment command.

```bash
bash scripts/validate_submission.sh
git add -- <only-the-files-for-this-extension>
git commit -m "Implement <extension name>"
git push -u origin assignment/<track>-<short-name>
```

Do not edit course workflows, validators, bundled datasets, environment locks,
or baseline tests. The PR checks reject these changes.

## Open one PR

Open a Draft PR from the student's branch to
`daisyrec-course-2026/daisyrec-course-base:main`.

Use this title format:

```text
[Assignment][Track] Add short extension name
```

Complete every section in the PR template. Continue development by pushing to
the same branch; do not open replacement PRs. Fast Check runs on every update.
When the work is complete and Fast Check is green, mark the PR ready for review;
Full Check then runs the baseline regression suite.

## Submission revision

The teaching team records the PR head commit SHA at the deadline. No student tag
is required. Later pushes do not replace the recorded grading revision. Final
grades are returned privately through the LMS.
