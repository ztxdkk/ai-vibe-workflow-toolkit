---

## Shared protocol integration

Use `docs/role-based-workflow.md`, `docs/phase-gates.md`, and `docs/client-project-acceptance-protocol.md` as the shared anchors. Read `PROJECT_STATUS.md` as the single phase source, discover open inbox messages, and report missing or stale evidence without modifying the project.

The inspection result must distinguish `observed`, `automated-pass`, `blocked`, `not-proven`, `stale`, and `inferred`. Never infer a later phase from a chat message, local cache, sibling path, or older candidate.
name: portable-project-state
description: Resume, take over, or inspect an existing software or AI project by identifying its authoritative root, rules, status, manifests, evidence, blockers, contradictions, and one safe next action. Use when asked to continue a project, understand where work stopped, prepare a handoff, or recover context across machines or AI assistants. Do not use for an already well-scoped edit when project identity and state are clear.
---

# Portable Project State

Build a trustworthy project snapshot before changing anything. Files and current machine state outrank conversational memory.

## Workflow

1. Resolve the exact outer project root. Do not infer it only from the current directory or an inner source folder.
2. Run `scripts/inspect_project_state.py <project-root> --json` and review warnings.
3. Read the applicable rule entry and authoritative status file completely. A parent rule applies only when its scope includes this project.
4. Read linked decisions, validation reports, and history only when status cites them or evidence conflicts.
5. Compare status claims with filesystem facts, manifests, version-control identity, and recent evidence. Never silently make one source agree with another.
6. Classify identity conservatively using `references/identity-and-evidence.md`.
7. If analysis was requested, stop after reporting. If implementation was requested, announce and perform one scoped next action, then update project-owned state according to its rules.

## Required Report

Report:

- Locked project root and why it is authoritative.
- Identity and confidence: `active-worktree`, `candidate`, `archived`, or `unknown`.
- Rules, status, manifests, and evidence inspected.
- Current phase, completed work, incomplete exit criteria, and new inputs.
- Blockers, decisions needed, stale claims, and contradictions.
- Strongest validation evidence and its limitations.
- Exactly one recommended next action.

Use evidence labels `observed`, `automated-pass`, `human-approved`, `inferred`, and `stale`. Never convert `pending`, `waiting`, or `needs validation` into `complete`.

## Safety

- Initial inspection is read-only.
- Do not build, run, install, move, rename, delete, archive, upload, reset, or rewrite status while discovering state.
- Do not treat timestamps alone as authority.
- Do not claim runtime, visual, security, release, or human approval from source inspection.

Read `references/identity-and-evidence.md` when identity or contradictory evidence matters.
