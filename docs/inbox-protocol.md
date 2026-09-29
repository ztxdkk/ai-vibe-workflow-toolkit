# Inbox Protocol

The inbox is the durable handoff channel between roles. Chat messages may explain context, but a task is not transferred until its message file exists.

## Layout

```text
.ai-collab/
├── inbox/{planner,architect,implementer,validator,visual-reviewer,release-reviewer}/
├── processed/
├── rejected/
└── HANDOFFS/
```

Message filenames are `MSG-<task-id>-<sequence>-<recipient>.md`.

## Required header

```yaml
message_id: MSG-TASK-012-003-validator
task_id: TASK-012
from: implementer
to: validator
created_at: 2026-09-27T10:00:00+08:00
priority: P1
status: open
project_phase: runtime-validation
evidence_required:
  - runtime-log
  - device-screenshot
```

## Required body

Every message states the problem or handoff, evidence paths, impact, allowed scope, excluded scope, completion conditions, next recipient, and not-proven items.

## Message lifecycle

```text
open -> claimed -> in-progress -> resolved -> verified
open -> blocked
open -> rejected
```

Only the recipient can claim a message. `resolved` means the sender reports a result; `verified` requires the receiving reviewer or validator to record evidence. A message cannot jump directly from `open` to `verified`.

## Safety rules

- Reject path traversal and absolute paths in message-controlled file references.
- Do not overwrite an existing message ID.
- Move processed messages to `processed/`; do not silently delete unresolved history.
- A message with missing evidence remains `blocked` or `not-proven`.
