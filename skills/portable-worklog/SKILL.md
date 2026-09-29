---

## Shared protocol integration

Use the fields and evidence labels from `docs/role-based-workflow.md` and `docs/phase-gates.md`. Worklog entries may summarize verified decisions, evidence, blockers, handoffs, and next gates, but worklog is not a second project-status source and cannot turn `not-proven` into `done`.
name: portable-worklog
description: Record work facts, maintain a local work ledger, prepare cross-device daily handoffs, and draft Chinese daily, weekly, monthly, meeting, retrospective, or performance reports. Use only when the user explicitly asks to record work, generate/update a handoff, or create a work report; do not record ordinary completed tasks automatically.
---

# Portable Worklog

Maintain a private, local work ledger and turn verified facts into human-readable work reports. Keep recording opt-in: never write a record merely because a task finished.

## Safety and portability

- Store data outside the skill directory. Never bundle ledger entries or generated reports with the skill.
- Use `CODEX_WORKLOG_DIR` when set; otherwise store data under `~/.codex/worklog`.
- Treat credentials, customer data, private URLs, proprietary source, raw chat logs, and confidential business data as prohibited.
- Read `WORKLOG_EXCLUDE_TERMS` as a comma-separated, case-insensitive list of project terms that must never enter the ledger or reports.
- Preserve `done`, `partial`, `blocked`, and `note`; never promote uncertain work to completed.
- Follow the employer's confidentiality, acceptable-use, retention, and transfer policies. Do not move prior-employer records into a new workplace.

## Record work

Trigger only for explicit requests such as `记录今天的工作`, `记录一下`, `保存工作进展`, or equivalent.

1. For a full-day request, audit the active project's status document and same-day change/validation records before writing. Do not rely only on the current chat when project documents exist.
2. Capture the user's actions first: direction, prioritization, review, correction, decision, coordination, and acceptance.
3. Capture execution facts second: result, evidence, blockers, lessons, improvements, and next steps.
4. Keep each entry concise and factual. Preserve uncertainty.
5. Run the bundled helper by resolving its path relative to this skill directory:

```bash
python3 <skill-dir>/scripts/worklog.py add \
  --project "项目名" \
  --summary "一句话成果" \
  --goals "周期目标" \
  --details "进度1;进度2" \
  --issues "问题或风险" \
  --insights "经验或判断" \
  --innovations "流程改进" \
  --next "下一步" \
  --tags "tag1,tag2"
```

6. Verify the same date's readable source file under `reports/素材/日报/` contains the new entry.

## Generate report material

Run one of:

```bash
python3 <skill-dir>/scripts/worklog.py report --period day --date YYYY-MM-DD
python3 <skill-dir>/scripts/worklog.py report --period week --date YYYY-MM-DD
python3 <skill-dir>/scripts/worklog.py report --period month --date YYYY-MM-DD
```

Treat helper output as source material, not a polished final report. Read `references/report-style.md` before producing a manager-facing report, weekly meeting brief, retrospective, or performance summary.

Default Chinese sections:

- 日报：`今日总结`、`明日计划`
- 周报：`进展同步`、`进展分析`、`下周计划`
- 月报：`本月目标`、`进展同步`、`下月计划`

For every polished or revised report:

- Save the latest file under `reports/<报告类型>/`.
- Save a new immutable version under `reports/<报告类型>/versions/` using `vNN-draft` or `vNN-final`.
- Never overwrite an older version.
- Keep report bodies copy-friendly plain text unless the user asks for another format.

## Cross-device handoff

When explicitly asked to generate or update a handoff on a source device:

1. Audit the full day from accessible status, task, development, and validation records.
2. Write one factual Markdown handoff under `WORKLOG_HANDOFF_DIR/YYYY-MM-DD/`. If the variable is unset, use `~/Documents/Worklog-Handoffs/YYYY-MM-DD/`.
3. Use sections: `今日工作概览`, `分项目进展`, `跨项目经验与流程改进`, `待整合事项`, `信息完整性说明`.
4. Merge same-day facts without overwriting another date.
5. Do not generate a formal report unless separately requested.
6. Do not upload, send, or synchronize automatically.

When a handoff is received on the aggregation device:

1. Read its date, source, update time, facts, evidence, risks, next steps, and completeness notes.
2. Merge with local records for the same period, removing duplicates while preserving source differences and the newest supported status.
3. Surface conflicts for user decision; never silently choose a conclusion.
4. Generate a formal report only when explicitly requested.

## Report quality

- Write from the user's work perspective, not the agent's execution chronology.
- Convert low-level commands and file changes into outcomes, decisions, risks, lessons, and follow-up.
- Avoid AI execution logs and pasted daily lists.
- Translate internal task-control language into the actual dependency and business impact.
- Never mention ledger mechanics, report-generation scripts, storage paths, or cross-device merge mechanics inside a manager-facing report.
- Do not invent metrics, ownership, validation, or plans.

## Scope boundary

This skill can be installed at a new employer, but only the reusable skill files should move. Start a fresh worklog data directory and reconfigure exclusion terms and handoff paths for the new environment. Never carry previous employer records or confidential source material forward.
