#!/usr/bin/env python3
"""Reject assignment changes to course-managed files."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import PurePosixPath


PROTECTED_FILES = {
    ".course-package.json",
    "ASSIGNMENT.md",
    "CONTRIBUTING.md",
    "EXTENSION_CONTRACT.md",
    "RUBRIC.md",
    "environment.yml",
    "environment-gpu.yml",
    "requirements-lock.txt",
    "requirements-lock-cpu.txt",
    "requirements.txt",
    "scripts/check_result.py",
    "scripts/check_pr_scope.py",
    "scripts/run_mf_baseline.sh",
    "scripts/run_smoke_test.sh",
    "scripts/validate_extension.py",
    "scripts/validate_submission.sh",
    "test.py",
    "tests/test_compatibility.py",
    "tests/test_extension_contract.py",
    "tests/test_installation.py",
    "tune.py",
}
PROTECTED_PREFIXES = (
    ".github/",
    "data/",
    "grader/",
)


def changed_files(base: str, head: str) -> list[str]:
    completed = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", base, head],
        check=True,
        capture_output=True,
        text=True,
    )
    return [line.strip() for line in completed.stdout.splitlines() if line.strip()]


def is_protected(path: str) -> bool:
    normalized = PurePosixPath(path).as_posix()
    return normalized in PROTECTED_FILES or normalized.startswith(PROTECTED_PREFIXES)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True, help="base commit SHA")
    parser.add_argument("--head", default="HEAD", help="head commit SHA")
    args = parser.parse_args()

    violations = [path for path in changed_files(args.base, args.head) if is_protected(path)]
    if violations:
        formatted = "\n  - ".join(violations)
        raise SystemExit(
            "assignment PR changes course-managed files:\n"
            f"  - {formatted}\n"
            "Contact the instructor if the approved extension requires one of these files."
        )

    print("PR scope check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
