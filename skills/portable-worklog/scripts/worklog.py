#!/usr/bin/env python3
"""Append local worklog entries and generate report-source drafts."""
from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


ROOT = Path(os.environ.get("CODEX_WORKLOG_DIR", Path.home() / ".codex" / "worklog")).expanduser()
ENTRIES = ROOT / "entries.jsonl"
REPORTS = ROOT / "reports"
MATERIALS = REPORTS / "素材"
REPORT_LABELS = {"day": "日报", "week": "周报", "month": "月报"}
EXCLUDED_TERMS = tuple(
    term.strip().casefold()
    for term in os.environ.get("WORKLOG_EXCLUDE_TERMS", "").split(",")
    if term.strip()
)


def is_excluded(value: Any) -> bool:
    text = str(value or "").casefold()
    return any(term in text for term in EXCLUDED_TERMS)


def parse_items(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.replace("\n", ";").split(";") if item.strip()]


def parse_tags(value: str | None) -> list[str]:
    return [item.strip() for item in (value or "").split(",") if item.strip()]


def load_entries() -> list[dict[str, Any]]:
    if not ENTRIES.exists():
        return []
    rows: list[dict[str, Any]] = []
    with ENTRIES.open(encoding="utf-8") as stream:
        for line in stream:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not is_excluded(row.get("project")):
                rows.append(row)
    return rows


def period_bounds(period: str, target: date) -> tuple[date, date]:
    if period == "day":
        return target, target
    if period == "week":
        start = target - timedelta(days=target.weekday())
        return start, start + timedelta(days=6)
    if period == "month":
        start = target.replace(day=1)
        next_month = start.replace(year=start.year + 1, month=1) if start.month == 12 else start.replace(month=start.month + 1)
        return start, next_month - timedelta(days=1)
    raise ValueError(period)


def render_report(period: str, target_date: str) -> str:
    target = datetime.strptime(target_date, "%Y-%m-%d").date()
    start, end = period_bounds(period, target)
    rows = []
    for row in load_entries():
        try:
            row_date = datetime.strptime(row.get("date", ""), "%Y-%m-%d").date()
        except (TypeError, ValueError):
            continue
        if start <= row_date <= end:
            rows.append(row)

    title = {"day": "日报素材", "week": "周报素材", "month": "月报素材"}[period]
    lines = [f"# {title}（{start.isoformat()} 至 {end.isoformat()}）", ""]
    if not rows:
        return "\n".join(lines + ["暂无记录。", ""])

    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row.get("project") or "未分类"].append(row)

    if period == "month":
        lines += ["## 本月目标", ""]
        goals = [(row.get("project") or "未分类", item) for row in rows for item in row.get("goals", [])]
        if goals:
            lines += [f"- 【{project}】{item}" for project, item in goals]
        else:
            lines.append(f"- 围绕 {'、'.join(sorted(grouped))} 等主题推进本月重点工作。")
        lines.append("")

    progress_heading = {"day": "今日总结", "week": "进展同步", "month": "进展同步"}[period]
    lines += [f"## {progress_heading}", ""]
    for project, items in sorted(grouped.items()):
        lines.append(f"### {project}")
        for item in items:
            protocol = []
            for key, label in (("role", "角色"), ("task_id", "任务"), ("phase", "阶段"), ("gate", "门禁"), ("next_gate", "下一门禁")):
                if item.get(key):
                    protocol.append(f"{label}={item[key]}")
            if item.get("evidence"):
                protocol.append("证据=" + ", ".join(item["evidence"]))
            if item.get("blocked_reason"):
                protocol.append("阻塞=" + item["blocked_reason"])
            if item.get("handoff_to"):
                protocol.append("交接=" + item["handoff_to"])
            suffix = f"；{'；'.join(protocol)}" if protocol else ""
            lines.append(f"- {item.get('summary', '').strip()}（{item.get('date', '')}）{suffix}")
            for field, label in (("details", "进度记录"), ("issues", "问题/风险"), ("insights", "经验沉淀"), ("innovations", "创新/改进")):
                for detail in item.get(field, []):
                    lines.append(f"  - {label}：{detail}")
        lines.append("")

    if period == "week":
        lines += ["## 进展分析", ""]
        issues = [(row.get("project") or "未分类", item) for row in rows for item in row.get("issues", [])]
        insights = [(row.get("project") or "未分类", item) for row in rows for item in row.get("insights", [])]
        improvements = [(row.get("project") or "未分类", item) for row in rows for item in row.get("innovations", [])]
        lines.append(f"- 共记录 {len(rows)} 条有效事项，覆盖 {len(grouped)} 个项目或主题。")
        if issues:
            lines.append("- 问题与风险：" + "；".join(f"【{project}】{item}" for project, item in issues[:5]) + "。")
        if insights:
            lines.append("- 经验沉淀：" + "；".join(f"【{project}】{item}" for project, item in insights[:5]) + "。")
        if improvements:
            lines.append("- 流程改进：" + "；".join(f"【{project}】{item}" for project, item in improvements[:5]) + "。")
        lines.append("")

    plan_heading = {"day": "明日计划", "week": "下周计划", "month": "下月计划"}[period]
    lines += [f"## {plan_heading}", ""]
    next_items = [(row.get("project") or "未分类", item) for row in rows for item in row.get("next", [])]
    lines += [f"- 【{project}】{item}" for project, item in next_items] or ["- 根据当前优先级继续推进未完成事项，并补充必要验证。"]
    return "\n".join(lines + [""])


def write_material(period: str, target_date: str, output: str = "") -> Path:
    path = Path(output).expanduser() if output else MATERIALS / REPORT_LABELS[period] / f"{period}-{target_date}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_report(period, target_date), encoding="utf-8")
    return path


def add_entry(args: argparse.Namespace) -> None:
    if is_excluded(args.project):
        raise SystemExit("Refusing to record a project matched by WORKLOG_EXCLUDE_TERMS")
    ROOT.mkdir(parents=True, exist_ok=True)
    now = datetime.now().astimezone()
    entry = {
        "timestamp": now.isoformat(timespec="seconds"),
        "date": args.date or now.date().isoformat(),
        "project": args.project or "未分类",
        "summary": args.summary.strip(),
        "goals": parse_items(args.goals),
        "details": parse_items(args.details),
        "issues": parse_items(args.issues),
        "insights": parse_items(args.insights),
        "innovations": parse_items(args.innovations),
        "next": parse_items(args.next),
        "status": args.status,
        "tags": parse_tags(args.tags),
        "role": args.role,
        "task_id": args.task_id,
        "phase": args.phase,
        "gate": args.gate,
        "evidence": parse_items(args.evidence),
        "blocked_reason": args.blocked_reason,
        "handoff_to": args.handoff_to,
        "next_gate": args.next_gate,
    }
    with ENTRIES.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(entry, ensure_ascii=False) + "\n")
    path = write_material("day", entry["date"])
    print(f"Recorded entry: {entry['date']} {entry['project']} - {entry['summary']}")
    print(f"Refreshed daily material: {path}")


def report(args: argparse.Namespace) -> None:
    text = render_report(args.period, args.date)
    path = write_material(args.period, args.date, args.output)
    print(text)
    print(f"Saved report draft: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)

    add = commands.add_parser("add", help="append one worklog entry")
    add.add_argument("--project", default="未分类")
    add.add_argument("--summary", required=True)
    add.add_argument("--goals", default="")
    add.add_argument("--details", default="")
    add.add_argument("--issues", default="")
    add.add_argument("--insights", default="")
    add.add_argument("--innovations", default="")
    add.add_argument("--next", default="")
    add.add_argument("--status", default="done", choices=["done", "partial", "blocked", "note"])
    add.add_argument("--tags", default="")
    add.add_argument("--role", default="")
    add.add_argument("--task-id", default="")
    add.add_argument("--phase", default="")
    add.add_argument("--gate", default="")
    add.add_argument("--evidence", default="")
    add.add_argument("--blocked-reason", default="")
    add.add_argument("--handoff-to", default="")
    add.add_argument("--next-gate", default="")
    add.add_argument("--date", default="")
    add.set_defaults(func=add_entry)

    rep = commands.add_parser("report", help="generate report-source material")
    rep.add_argument("--period", required=True, choices=["day", "week", "month"])
    rep.add_argument("--date", default=date.today().isoformat())
    rep.add_argument("--output", default="")
    rep.set_defaults(func=report)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
