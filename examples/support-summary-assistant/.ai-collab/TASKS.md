# Task Ledger

## TASK-001 - Define structured summary contract

- Status: accepted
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
- Owner role: implementer
- Goal: remove direct identifiers before any provider request
- Scope: local preprocessing and synthetic tests
- Out of scope: production deployment, retention configuration, and real customer data
- Inputs: approved redaction categories and synthetic fixtures
- Acceptance: synthetic identifiers are removed, non-identifying context remains useful, and no raw input appears in logs
- Dependencies: DECISION-002 provider and retention policy
- Risk: high
- Next action: human owner reviews provider retention terms and records DECISION-002
