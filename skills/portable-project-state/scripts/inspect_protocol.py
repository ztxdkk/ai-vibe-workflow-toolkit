"""Validate the shared role, inbox, scope, phase, and evidence protocol."""
from __future__ import annotations

import argparse
import json
import re
from itertools import combinations
from pathlib import Path

ROLES = {"planner", "architect", "implementer", "validator", "visual-reviewer", "release-reviewer", "human-owner"}
PHASES = [
    "discovery", "specification", "resource-preflight", "implementation",
    "static-validation", "runtime-validation", "device-validation",
    "visual-review", "release-audit", "human-acceptance", "archived",
]
EVIDENCE = {"observed", "automated-pass", "runtime-pass", "device-pass", "visual-pass", "human-approved", "blocked", "not-proven", "stale", "inferred"}
HEADER = ("message_id", "task_id", "from", "to", "created_at", "priority", "status", "project_phase", "evidence_required")
MESSAGE_STATUSES = {"open", "claimed", "in-progress", "resolved", "verified", "blocked", "rejected"}
TASK_STATUSES = {"backlog", "ready", "in-progress", "review", "accepted", "blocked", "rework", "cancelled"}
PHASE_TRANSITIONS = {
    "discovery": {"specification", "blocked", "cancelled"},
    "specification": {"resource-preflight", "blocked", "rework", "cancelled"},
    "resource-preflight": {"implementation", "blocked", "rework", "cancelled"},
    "implementation": {"static-validation", "blocked", "rework", "cancelled"},
    "static-validation": {"runtime-validation", "blocked", "rework", "cancelled"},
    "runtime-validation": {"device-validation", "blocked", "rework", "cancelled"},
    "device-validation": {"visual-review", "blocked", "rework", "cancelled"},
    "visual-review": {"release-audit", "blocked", "rework", "cancelled"},
    "release-audit": {"human-acceptance", "blocked", "rework", "cancelled"},
    "human-acceptance": {"archived", "blocked", "rework", "cancelled"},
    "archived": set(),
}
MESSAGE_TRANSITIONS = {
    "open": {"claimed", "blocked", "rejected"},
    "claimed": {"in-progress", "blocked", "rejected"},
    "in-progress": {"resolved", "blocked", "rejected"},
    "resolved": {"verified", "rework", "blocked"},
    "verified": set(),
    "blocked": {"open", "in-progress", "rejected"},
    "rejected": set(),
}


def parse_header(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    result: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"')
    return result


def parse_list_field(value: str) -> list[str]:
    value = value.strip().strip("[]")
    return [item.strip().strip("'\"") for item in value.split(",") if item.strip()]


def task_records(root: Path) -> list[dict[str, object]]:
    ledger = root / ".ai-collab" / "TASKS.md"
    if not ledger.exists():
        ledger = root / "TASKS.md"
    if not ledger.exists():
        return []
    records: list[dict[str, object]] = []
    current: dict[str, object] | None = None
    for line in ledger.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^##\s+(TASK-[A-Za-z0-9_-]+)", line)
        if match:
            if current:
                records.append(current)
            current = {"task_id": match.group(1), "fields": {}, "include": [], "exclude": []}
            continue
        if current:
            field = re.match(r"^-\s+([^:]+):\s*(.*)$", line)
            if field:
                key, value = field.group(1).strip().lower().replace(" ", "_"), field.group(2).strip()
                current["fields"][key] = value
                if key in {"include", "scope_include"}:
                    current["include"] = parse_list_field(value)
                if key in {"exclude", "out_of_scope", "scope_exclude"}:
                    current["exclude"] = parse_list_field(value)
    if current:
        records.append(current)
    return records


def scope_overlap(left: list[str], right: list[str]) -> bool:
    def normalized(values: list[str]) -> set[str]:
        return {value.replace("\\", "/").strip("/") for value in values if value.strip()}
    a, b = normalized(left), normalized(right)
    return any(x == y or x.startswith(y + "/") or y.startswith(x + "/") for x in a for y in b)


def inspect(root: Path) -> dict:
    issues: list[str] = []
    status = root / "PROJECT_STATUS.md"
    if not status.exists():
        status = root / ".ai-collab" / "STATUS.md"
    phase = None
    if status.exists():
        match = re.search(r"(?im)^[-*]?\s*(?:project_)?phase:\s*`?([a-z0-9-]+)", status.read_text(encoding="utf-8"))
        phase = match.group(1) if match else None
    if phase and phase not in PHASES and phase not in {"blocked", "rework", "cancelled", "stale"}:
        issues.append(f"invalid phase: {phase}")
    phase_history = []
    if status.exists():
        history_match = re.search(r"(?is)phase[ _-]*history:\s*\[([^]]*)\]", status.read_text(encoding="utf-8"))
        if history_match:
            phase_history = parse_list_field(history_match.group(1))
            for previous, current in zip(phase_history, phase_history[1:]):
                if current not in PHASE_TRANSITIONS.get(previous, set()):
                    issues.append(f"illegal phase transition: {previous} -> {current}")

    tasks = task_records(root)
    task_ids = [str(item["task_id"]) for item in tasks]
    if len(task_ids) != len(set(task_ids)):
        issues.append("duplicate task_id")
    for task in tasks:
        fields = task["fields"]
        if fields.get("status") and fields["status"] not in TASK_STATUSES:
            issues.append(f"{task['task_id']} invalid status: {fields['status']}")
        owner_key = "owner" if "owner" in fields else "owner_role" if "owner_role" in fields else None
        if not owner_key:
            issues.append(f"{task['task_id']} missing field: owner")
        if "phase" not in fields:
            issues.append(f"{task['task_id']} missing field: phase")
        if owner_key and fields.get(owner_key) not in ROLES:
            issues.append(f"{task['task_id']} invalid owner role")
    for left, right in combinations(tasks, 2):
        if scope_overlap(left["include"], right["include"]):
            issues.append(f"scope overlap: {left['task_id']} and {right['task_id']}")

    inbox = root / ".ai-collab" / "inbox"
    messages = []
    message_ids: set[str] = set()
    if inbox.exists():
        for path in sorted(inbox.rglob("*.md")):
            header = parse_header(path)
            missing = [key for key in HEADER if key not in header]
            if missing:
                issues.append(f"{path.relative_to(root)} missing header: {','.join(missing)}")
            if header.get("from") not in ROLES:
                issues.append(f"{path.relative_to(root)} invalid from role")
            if header.get("to") not in ROLES:
                issues.append(f"{path.relative_to(root)} invalid to role")
            if header.get("project_phase") and header["project_phase"] not in PHASES:
                issues.append(f"{path.relative_to(root)} invalid project_phase")
            if header.get("status") not in MESSAGE_STATUSES:
                issues.append(f"{path.relative_to(root)} invalid message status")
            message_id = header.get("message_id")
            if message_id in message_ids:
                issues.append(f"duplicate message_id: {message_id}")
            if message_id:
                message_ids.add(message_id)
            previous_status = header.get("previous_status")
            if previous_status and header.get("status") not in MESSAGE_TRANSITIONS.get(previous_status, set()):
                issues.append(f"illegal message transition: {previous_status} -> {header.get('status')}")
            messages.append({"path": str(path.relative_to(root)), "header": header})

    return {"project_root": str(root.resolve()), "phase": phase, "tasks": tasks, "open_inbox_messages": messages, "issues": issues, "result": "pass" if not issues else "fail"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    payload = inspect(args.root)
    print(json.dumps(payload, ensure_ascii=False, indent=2) if args.json else payload)
    return 0 if payload["result"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
