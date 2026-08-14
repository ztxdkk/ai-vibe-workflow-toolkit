# AI Collaboration Contract

## Authority

- Human owner: product owner
- Project root: this example directory
- Current mode: review
- Human approval required for: provider selection, data retention, privacy boundaries, production deployment, external delivery, and acceptance of evaluation thresholds.

## Roles

- Planner: defines user outcome and evaluation criteria.
- Architect: owns privacy boundary, data contracts, and failure policy.
- Implementer: changes approved scope and supplies exact evidence.
- Reviewer: independently checks data flow, evaluation results, and regression risk.

## Project Commands

- Setup: not included in this documentation-only example
- Test: `python3 -m unittest discover -s tests -v` from the repository root
- Build: not applicable
- Lint/type check: not applicable

## Protected Areas

- Raw conversations must never be placed in prompts before local redaction.
- Credentials must come from the host environment and must never be logged.
- Failed schema validation must not be presented as a trusted summary.
- No production mutation, upload, or deployment without explicit authority.

## Session Rule

Read `.ai-collab/STATUS.md`, `TASKS.md`, `DECISIONS.md`, and `VALIDATION.md`; declare role, task ID, scope, and next action before edits. Record material state changes as work proceeds.
