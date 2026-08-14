# Decision Log

## DECISION-001 - Redact before provider access

- Status: accepted
- Owner: human product owner
- Decision: direct identifiers are removed locally before any model-provider request
- Evidence: privacy boundary review and synthetic data-flow trace
- Alternatives: send raw input under provider retention controls; rejected because it increases exposure
- Consequence: redaction quality becomes a release gate and must be evaluated separately from summary quality

## DECISION-002 - Model provider and retention policy

- Status: pending
- Owner: human product owner
- Decision needed: choose an approved provider and retention configuration
- Consequence: TASK-002 remains blocked until the privacy contract is explicit
