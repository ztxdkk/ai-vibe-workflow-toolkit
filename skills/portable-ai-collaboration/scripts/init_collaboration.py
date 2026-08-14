#!/usr/bin/env python3
"""Initialize or inspect a small cross-assistant AI collaboration scaffold."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

FILES = {
    "AI_COLLAB.md": """# AI Collaboration Contract

## Authority

- Human owner: <name or role>
- Project root: <absolute path>
- Current mode: solo / review / team
- Human approval required for: architecture, public contracts, persistent data, authentication, permissions, privacy, production deployment, destructive actions, and external delivery.

## Roles

- Planner: clarifies outcomes and acceptance criteria; does not implement unapproved high-impact changes.
- Architect: defines boundaries and reviews high-impact design.
- Implementer: changes only approved scope and supplies evidence.
- Reviewer: independently checks criteria, integration, regressions, and evidence.

## Project Commands

- Setup: <command>
- Test: <command>
- Build: <command>
- Lint/type check: <command>

## Protected Areas

- Secrets and credentials: never print or commit.
- Production and external systems: no mutation without explicit authority.
- Add project-specific protected paths here.

## Session Rule

Read `.ai-collab/STATUS.md`, `TASKS.md`, `DECISIONS.md`, and `VALIDATION.md`; declare role, task ID, scope, and next action before edits. Record material state changes as work proceeds.
""",
    ".ai-collab/STATUS.md": """# Project Status

- Phase: discovery
- Latest verified state: scaffold initialized; project facts not yet verified
- Active task: none
- Blockers: none recorded
- Decisions needed: configure this scaffold for the project
- Next action: inspect project rules, manifests, and current evidence
""",
    ".ai-collab/TASKS.md": """# Task Ledger

States: backlog -> ready -> in-progress -> review -> accepted
Alternatives: blocked, rework, cancelled

## TASK-001 - Configure collaboration contract
- Status: ready
- Owner role: planner
- Goal: replace placeholders with verified project facts
- Scope: AI_COLLAB.md and .ai-collab files only
- Out of scope: source changes
- Acceptance: commands, protected areas, roles, and approval boundaries are explicit
- Dependencies: none
- Risk: low
- Next action: inspect existing project rules and commands
""",
    ".ai-collab/DECISIONS.md": """# Decision Log

Record only consequential decisions. Include date, decision, owner, evidence, alternatives, consequences, and superseded decision when applicable.
""",
    ".ai-collab/VALIDATION.md": """# Validation Ledger

For each check record date, exact target, command or method, result, limitations, and whether a material change occurred afterward. Automated success does not imply human acceptance or delivery authority.
""",
}


def target_map(root: Path) -> dict[str, Path]:
    return {name: root / name for name in FILES}


def check(root: Path) -> dict[str, object]:
    targets = target_map(root)
    return {
        "project_root": str(root),
        "present": [name for name, path in targets.items() if path.is_file()],
        "missing": [name for name, path in targets.items() if not path.is_file()],
    }


def init(root: Path) -> dict[str, object]:
    if not root.is_dir():
        raise SystemExit(f"project root is not a directory: {root}")
    created: list[str] = []
    skipped: list[str] = []
    for name, path in target_map(root).items():
        if path.exists():
            skipped.append(name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        content = FILES[name]
        if name == "AI_COLLAB.md":
            content = content.replace("<absolute path>", str(root))
        path.write_text(content, encoding="utf-8")
        created.append(name)
    return {"project_root": str(root), "created": created, "skipped_existing": skipped}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "check"))
    parser.add_argument("project_root")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.project_root).expanduser().resolve()
    result = init(root) if args.action == "init" else check(root)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
