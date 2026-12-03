#!/usr/bin/env python3
"""Read-only, best-effort repository context collector. Emits JSON to stdout."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path
from typing import Any

IGNORED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", ".mypy_cache",
    ".pytest_cache", ".ruff_cache", "dist", "build", ".next", "coverage",
    ".idea", ".vscode", ".tox", ".cache",
}
MANIFESTS = {
    "pyproject.toml", "uv.lock", "requirements.txt", "Pipfile", "poetry.lock",
    "package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json",
    "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "Gemfile",
}
ENTRY_NAMES = {
    "main.py", "app.py", "__main__.py", "main.ts", "main.tsx",
    "index.ts", "index.tsx", "server.py", "manage.py",
}
SECRET_NAME_PARTS = (".env", "secret", "credential", "private", "id_rsa", "id_ed25519")


def run_git(root: Path, *args: str) -> dict[str, Any]:
    try:
        p = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True, text=True, timeout=15, check=False,
        )
        return {"returncode": p.returncode, "stdout": p.stdout.strip(), "stderr": p.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"returncode": -1, "stdout": "", "stderr": str(exc)}


def safe_relative(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def walk(root: Path, max_depth: int) -> tuple[list[str], list[str], list[str]]:
    tree: list[str] = []
    manifests: list[str] = []
    entries: list[str] = []
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = sorted(d for d in dirs if d not in IGNORED_DIRS and not d.startswith("."))
        if depth >= max_depth:
            dirs[:] = []
        for name in sorted(files):
            path = current_path / name
            rel = safe_relative(path, root)
            # Do not inspect or emit secret-like filenames.
            if any(part in name.lower() for part in SECRET_NAME_PARTS):
                continue
            if name in MANIFESTS:
                manifests.append(rel)
            if name in ENTRY_NAMES:
                entries.append(rel)
            if len(tree) < 1200:
                tree.append(rel)
    return tree, manifests, entries


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="Repository root (default: current directory)")
    parser.add_argument("--max-depth", type=int, default=5)
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")

    tree, manifests, entries = walk(root, max(1, args.max_depth))
    git = {
        "is_repository": run_git(root, "rev-parse", "--is-inside-work-tree"),
        "branch": run_git(root, "branch", "--show-current"),
        "status_short": run_git(root, "status", "--short"),
        "recent_commits": run_git(root, "log", "-5", "--oneline", "--decorate"),
        "changed_paths": run_git(root, "diff", "--name-status", "HEAD"),
        "staged_paths": run_git(root, "diff", "--cached", "--name-status"),
    }
    payload = {
        "repository_root": str(root),
        "note": "Read-only best-effort metadata. No source contents, secrets, or test results are collected.",
        "git": git,
        "dependency_manifests": sorted(set(manifests)),
        "likely_entry_points": sorted(set(entries)),
        "project_files": tree,
        "test_directories": sorted(
            p for p in tree
            if Path(p).name.lower() in {"tests", "test", "__tests__"}
        ),
    }
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
