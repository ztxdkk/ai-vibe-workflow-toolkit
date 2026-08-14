#!/usr/bin/env python3
"""Read-only, dependency-free inventory of a software or AI project."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

STATUS_PATHS = (
    "PROJECT_STATUS.md", "STATUS.md", "status.md", "docs/status.md",
    "docs/STATUS.md", "docs/project-status.md", "HANDOFF.md",
)
RULE_NAMES = ("AGENTS.md", "CLAUDE.md", "AI_COLLAB.md", "PROJECT_RULES.md", "RULES.md", "CONTRIBUTING.md")
MANIFEST_NAMES = (
    "package.json", "pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod",
    "Package.swift", "pom.xml", "build.gradle", "build.gradle.kts", "Gemfile",
    "composer.json", "Dockerfile", "docker-compose.yml", "Makefile",
)
EXCLUDED = {".git", "node_modules", ".venv", "venv", "__pycache__", ".idea", ".vscode", "DerivedData"}


def utc_mtime(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).isoformat()


def discover_named(root: Path, names: tuple[str, ...]) -> list[Path]:
    return [root / name for name in names if (root / name).is_file()]


def discover_rules(root: Path, max_parents: int = 3) -> list[Path]:
    found: list[Path] = []
    current = root
    for _ in range(max_parents + 1):
        for name in RULE_NAMES:
            item = current / name
            if item.is_file() and item not in found:
                found.append(item)
        if current.parent == current:
            break
        current = current.parent
    return found


def walk_files(root: Path, limit: int = 12) -> list[dict[str, object]]:
    candidates: list[Path] = []
    for item in root.rglob("*"):
        if any(part in EXCLUDED for part in item.relative_to(root).parts):
            continue
        if item.is_file() and not item.is_symlink():
            candidates.append(item)
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return [{"path": str(p.relative_to(root)), "modified_utc": utc_mtime(p), "bytes": p.stat().st_size} for p in candidates[:limit]]


def git_identity(root: Path) -> dict[str, object] | None:
    dotgit = root / ".git"
    if not dotgit.exists():
        return None
    git_dir = dotgit
    if dotgit.is_file():
        line = dotgit.read_text(encoding="utf-8", errors="replace").strip()
        if line.startswith("gitdir:"):
            git_dir = (root / line.split(":", 1)[1].strip()).resolve()
    head = git_dir / "HEAD"
    if not head.is_file():
        return {"present": True, "head": None}
    value = head.read_text(encoding="ascii", errors="replace").strip()
    if value.startswith("ref: "):
        ref = value[5:]
        ref_file = git_dir / ref
        commit = ref_file.read_text(encoding="ascii", errors="replace").strip() if ref_file.is_file() else None
        return {"present": True, "ref": ref, "commit": commit}
    return {"present": True, "ref": None, "commit": value}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--recent", type=int, default=12)
    args = parser.parse_args()
    root = Path(args.project_root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    statuses = discover_named(root, STATUS_PATHS)
    rules = discover_rules(root)
    manifests = discover_named(root, MANIFEST_NAMES)
    manifests += sorted(p for pattern in ("*.sln", "*.csproj", "*.xcodeproj") for p in root.glob(pattern))
    warnings: list[str] = []
    if not statuses:
        warnings.append("No recognized project status file was found at the root.")
    if len(statuses) > 1:
        warnings.append("Multiple status candidates exist; authority must be resolved from project rules.")
    if not rules:
        warnings.append("No recognized rule entry was found at the root or nearby parents.")
    if not manifests:
        warnings.append("No common build or dependency manifest was found at the root.")

    report = {
        "project_root": str(root),
        "observed_utc": datetime.now(tz=timezone.utc).isoformat(),
        "status_candidates": [{"path": str(p), "modified_utc": utc_mtime(p)} for p in statuses],
        "rule_entries": [{"path": str(p), "modified_utc": utc_mtime(p)} for p in rules],
        "manifests": [str(p) for p in manifests],
        "version_control": git_identity(root),
        "recent_files": walk_files(root, max(1, min(args.recent, 100))),
        "warnings": warnings,
        "limitations": ["Inventory does not prove build, runtime, review, security, or delivery readiness."],
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Project root: {root}")
        print(f"Status candidates: {len(statuses)}; rules: {len(rules)}; manifests: {len(manifests)}")
        print(f"Version control: {report['version_control'] or 'not found'}")
        for warning in warnings:
            print(f"WARNING: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
