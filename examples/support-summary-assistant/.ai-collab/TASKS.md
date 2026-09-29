# Task Ledger

## TASK-001 - Define structured summary contract

- Status: accepted
- Phase: human-acceptance
- Owner role: architect
- Goal: define a stable output contract for topic, urgency, actions, and confidence
- Scope: synthetic schema and failure policy
- Out of scope: model provider integration and production data
- Inputs: synthetic conversations only
- Acceptance: required fields and invalid-output fallback are documented and independently reviewed
- Dependencies: none
- Risk: medium
- Next action: none

## TASK-002 - Implement local redaction boundary

- Status: blocked
- Phase: static-validation
- Owner role: implementer
- Goal: remove direct identifiers before any provider request
- Scope: local preprocessing and synthetic tests
- Out of scope: production deployment, retention configuration, and real customer data
- Inputs: approved redaction categories and synthetic fixtures
- Acceptance: synthetic identifiers are removed, non-identifying context remains useful, and no raw input appears in logs
- Dependencies: DECISION-002 provider and retention policy
- Risk: high
- Next action: human owner reviews provider retention terms and records DECISION-002

## Task field contract

Every task must also declare `task_id`, `phase`, `gate`, `owner`, `reviewer`, `scope.include`, `scope.exclude`, `depends_on`, `evidence_required`, `blocked_reason`, and `next_safe_step`. A task without required evidence cannot enter `accepted`.

## Parallel scope example

```yaml
task_id: TASK-003
owner: validator
reviewer: human-owner
phase: static-validation
scope:
  include: [examples/support-summary-assistant/.ai-collab/]
  exclude: [production/, secrets/]
depends_on: [TASK-001]
evidence_required: [contract-review, synthetic-test]
gate: privacy-review
```
