# Role-Based Workflow

This document is the shared anchor for role names, responsibilities, evidence boundaries, and approval authority.

## Roles

| Role | Owns | Produces | Must not do |
|---|---|---|---|
| `planner` | scope, dependencies, phase plan | task cards and acceptance targets | declare delivery acceptance |
| `architect` | boundaries, interfaces, change risks | architecture notes and parallel scopes | silently change another owner's scope |
| `implementer` | approved code, resource, or configuration changes | change summary and local checks | mark work as independently verified |
| `validator` | deterministic checks and runtime evidence | validation records and unresolved gaps | convert missing evidence into pass |
| `visual-reviewer` | device screenshots, visibility, proportion, safe areas, hit areas | visual review records | infer visual success from source code alone |
| `release-reviewer` | candidate identity, integrity, privacy, closure gates | release audit | upload, distribute, or authorize release |
| `human-owner` | final trade-offs and delivery authority | accept, rework, block, or authorize decision | delegate final authority to an AI role |

## Shared task fields

Every task, inbox message, handoff, and validation record uses these anchors where applicable:

```yaml
task_id: TASK-000
role: implementer
phase: implementation
gate: static-validation
status: in-progress
scope:
  include: []
  exclude: []
depends_on: []
evidence_required: []
evidence: []
blocked_reason: null
next_safe_step: null
```

`task_id`, `phase`, `gate`, `status`, and evidence identity must not be inferred from a chat window. They must be written in the project files.

## Authority boundaries

- Implementation is not acceptance.
- Automated validation is not runtime proof.
- Runtime proof is not device or visual proof.
- A visual review is not release authorization.
- Only `human-owner` can authorize delivery.
- A role may report `blocked` or `not-proven` without waiting for another role to rewrite the result.
