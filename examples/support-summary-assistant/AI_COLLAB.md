# AI Collaboration Contract

## Authority

- Human owner: product owner
- Project root: this example directory
- Current mode: review
- Human approval required for: provider selection, data retention, privacy boundaries, production deployment, external delivery, and acceptance of evaluation thresholds.

## Roles

- Planner: defines scope, dependencies, phase plan, and acceptance targets.
- Architect: owns privacy boundary, data contracts, interfaces, and parallel scopes.
- Implementer: changes approved scope and supplies exact evidence.
- Validator: runs deterministic and runtime checks without accepting its own implementation.
- Visual reviewer: checks device-specific presentation evidence when a UI exists.
- Release reviewer: checks candidate identity, integrity, privacy, and closure gates.
- Human owner: makes final acceptance and delivery decisions.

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

## Shared protocol

Use the repository documents `docs/role-based-workflow.md`, `docs/inbox-protocol.md`, `docs/parallel-development-protocol.md`, and `docs/phase-gates.md` as the canonical definitions. Handoffs go through `.ai-collab/inbox/`; implementation, validation, human acceptance, and delivery authorization remain separate.
