#!/usr/bin/env python3
"""Lightweight validator for generated lifecycle context documents."""
from __future__ import annotations

import argparse
from pathlib import Path

ARTIFACTS_DIR = Path("docs/project-artifacts")

REQUIRED = {
    ARTIFACTS_DIR / "PROJECT_CONTEXT.md": [
        "Project overview",
        "Technology stack",
        "Current state",
        "Context handoff",
    ],
    ARTIFACTS_DIR / "PROJECT_PROGRESS.md": [
        "Current milestone",
        "Completed and verified",
        "Open questions",
    ],
    ARTIFACTS_DIR / "PROJECT_CHANGELOG.md": [
        "PROJECT_CHANGELOG",
    ],
    ARTIFACTS_DIR / "NEXT_STEPS.md": [
        "Current objective",
        "Next recommended task",
        "Prioritized backlog",
    ],
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    for relative_path, headings in REQUIRED.items():
        path = root / relative_path
        filename = relative_path.as_posix()
        if not path.is_file():
            errors.append(f"Missing required file: {filename}")
            continue
        content = path.read_text(encoding="utf-8")
        for heading in headings:
            if heading.lower() not in content.lower():
                errors.append(f"{filename}: missing expected section/text: {heading}")
        if "TODO" in content or "[TBD]" in content:
            warnings.append(f"{filename}: contains TODO or [TBD] placeholders")

    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    if not errors:
        print("PASS: lifecycle context files exist and required sections are present.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
