#!/usr/bin/env python3
from __future__ import annotations

import argparse
import ast
import importlib
import sys
from pathlib import Path

import yaml


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))


ALLOWED_MODULES = {
    "splitter",
    "sampler",
    "metric",
    "loss",
    "model",
    "dataset-loader",
    "configuration",
    "approved-other",
}
REQUIRED_PATHS = (
    Path("extension.yaml"),
    Path("REPORT.md"),
    Path("README.md"),
    Path("tests/test_extension.py"),
    Path("experiments/run_extension.sh"),
)
PLACEHOLDER_MARKERS = {
    Path("REPORT.md"): ("REPLACE_ME",),
    Path("tests/test_extension.py"): ("REPLACE_WITH_EXTENSION_TEST",),
    Path("experiments/run_extension.sh"): ("REPLACE_WITH_EXTENSION_EXPERIMENT",),
}


def load_entry_point(value: str) -> object:
    module_name, separator, attribute_name = value.partition(":")
    if not separator or not module_name or not attribute_name:
        raise ValueError("extension.entry_point must use module.path:attribute syntax")
    module = importlib.import_module(module_name)
    return getattr(module, attribute_name)


def has_extension_test(path: Path) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test_")
        for node in ast.walk(tree)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template-ok", action="store_true")
    args = parser.parse_args()

    missing = [str(path) for path in REQUIRED_PATHS if not path.is_file()]
    if missing:
        raise SystemExit(f"missing required files: {', '.join(missing)}")

    config = yaml.safe_load(Path("extension.yaml").read_text(encoding="utf-8"))
    github_username = str(
        config.get("student", {}).get("github_username", "")
    ).strip()
    extension = config.get("extension", {})
    module = str(extension.get("module", "")).strip()
    name = str(extension.get("name", "")).strip()
    entry_point = str(extension.get("entry_point", "")).strip()
    command = str(config.get("experiment", {}).get("command", "")).strip()

    if module not in ALLOWED_MODULES:
        raise SystemExit(f"unsupported extension.module: {module!r}")
    if not github_username or not name or not entry_point or not command:
        raise SystemExit(
            "GitHub username, extension name, entry_point, and experiment command are required"
        )
    if not args.template_ok:
        manifest_has_placeholder = (
            "REPLACE_ME" in github_username
            or "replace_me" in name.lower()
            or "REPLACE" in command.upper()
        )
        file_has_placeholder = any(
            marker in path.read_text(encoding="utf-8")
            for path, markers in PLACEHOLDER_MARKERS.items()
            for marker in markers
        )
        if manifest_has_placeholder or file_has_placeholder:
            raise SystemExit("replace all starter placeholders before submission")
        if not has_extension_test(Path("tests/test_extension.py")):
            raise SystemExit(
                "tests/test_extension.py must define at least one test_* function"
            )
    load_entry_point(entry_point)
    print(f"Extension contract valid: {module}/{name} -> {entry_point}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
