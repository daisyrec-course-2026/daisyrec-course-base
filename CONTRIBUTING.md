# Contributing an Assignment Extension

Each student submits one focused DaisyRec function extension through one pull
request. Assignment PRs are reviewed and graded but normally not merged.

## Fork and branch

```bash
git clone git@github.com:<github-username>/daisyrec-course-base.git
cd daisyrec-course-base
git remote add upstream git@github.com:daisyrec-course-2026/daisyrec-course-base.git
git fetch upstream
git switch -c assignment/<track>-<short-name> upstream/main
bash scripts/run_smoke_test.sh
```

`origin` is your fork and `upstream` is the course repository. The branch name
above is a recommendation, not an enforced rule. Do not work directly on
`main`.

## Implement and validate

Keep the change focused on one extension. Replace the starter test, complete
`REPORT.md`, and provide the experiment command.

```bash
bash scripts/validate_submission.sh
git add -- <files-for-this-extension>
git commit -m "Implement <extension name>"
git push -u origin assignment/<track>-<short-name>
```

Student PRs may change extension code, tests, documentation, and configuration.
They must not change `.github/workflows/` or bundled `data/`.

## Open one PR

Open a PR from your branch to
`daisyrec-course-2026/daisyrec-course-base:main`. Use this suggested title:

```text
[Assignment][Track] Add short extension name
```

Write your Student ID in the PR template, complete every section, and keep all
later fixes in this same PR. The single `PR Check` runs the public test suite and
MostPop smoke test on every update.

Student IDs in PR bodies are public. Do not include passwords, tokens, private
keys, grades, or generated result files.

## Deadline

Open the PR before the announced deadline and stop pushing afterward. The
teaching team grades the latest PR state
available at the deadline and normally closes the PR after grading.
