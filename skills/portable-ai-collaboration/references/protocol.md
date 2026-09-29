# Collaboration Protocol

## Durable file set

- `AI_COLLAB.md`: project-specific authority, roles, commands, protected areas, and escalation rules.
- `.ai-collab/STATUS.md`: current phase, latest verified state, blockers, and one next action.
- `.ai-collab/TASKS.md`: active task ledger and state transitions.
- `.ai-collab/DECISIONS.md`: consequential decisions with rationale and alternatives.
- `.ai-collab/VALIDATION.md`: commands, target identity, results, limitations, and human approvals.

Keep these concise. Link to detailed design or review documents instead of duplicating them.

## Task record

```markdown
## TASK-001 - <title>
- Status: ready
- Owner role: implementer
- Goal: <observable outcome>
- Scope: <allowed files/systems>
- Out of scope: <explicit exclusions>
- Inputs: <requirements and evidence>
- Acceptance: <specific checks and expected results>
- Dependencies: <task IDs or decisions>
- Risk: low / medium / high
- Next action: <one action>
```

## Progress update

```text
[TASK-001][validating] Running <named check> on <exact target>.
Completed: <concrete result>
Next: <one next action>
```

For a blocker:

```text
[TASK-001][blocked][P1]
Cause: <observed fact>
Impact: <what cannot proceed>
Tried: <safe attempts and results>
Need: <specific human decision, permission, or missing evidence>
```

## Handoff

```markdown
## TASK-001 handoff - YYYY-MM-DD HH:MM
- From role: <role>
- To role: <role or human>
- Exact target: <path, branch, version, or hash>
- Changed: <files and behavior>
- Evidence: <checks and results>
- Not proven: <limitations>
- Open risks: <items>
- Decision needed: <none or exact question>
- Next action: <one action>
```

## Acceptance

Review against the task's stated acceptance criteria, not the implementer's interpretation. Record:

- Exact target identity.
- Criteria and observed result.
- Static checks, tests, build, runtime, integration, and human checks as applicable.
- End-to-end data/control-flow evidence where mocks can hide gaps.
- Regression risk and tested scenarios.
- Result: `accepted`, `rework`, or `blocked`.

The reviewer may be another AI for analysis, but the human retains consequential approval and delivery authority.
