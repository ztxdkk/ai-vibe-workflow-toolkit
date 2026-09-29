# Parallel Development Protocol

Parallel work means separate, explicit scopes; it does not mean multiple windows silently editing the same responsibility.

## Required task scope

```yaml
task_id: TASK-012
owner: implementer
reviewer: validator
phase: implementation
scope:
  include:
    - src/ui/
  exclude:
    - release/
    - .ai-collab/
depends_on:
  - TASK-009
evidence_required:
  - unit-test
  - runtime-log
gate: runtime-validation
```

## Ownership rules

- Every task has one owner and, for acceptance-bearing work, one reviewer.
- Include and exclude paths are explicit and must not overlap another active task without a recorded decision.
- Resource, logic, documentation, test, and release work should use separate scopes when possible.
- A role must not modify files outside its declared scope without an updated task card.
- Conflicts enter `blocked`; they are not resolved by silent overwrite.
- Handoffs use the inbox protocol and update the shared project status.

## Merge and review boundary

An implementer reports a candidate. A validator or visual reviewer independently checks the required evidence. A human owner decides acceptance or delivery authority. Passing local checks never grants acceptance by itself.
