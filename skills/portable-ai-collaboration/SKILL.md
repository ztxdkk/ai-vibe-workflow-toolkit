---

## Shared protocol integration

Use `docs/role-based-workflow.md`, `docs/inbox-protocol.md`, and `docs/parallel-development-protocol.md` as the canonical role and handoff definitions. Every task has a unique ID, owner, reviewer when acceptance is required, explicit include/exclude scope, phase, gate, dependencies, and evidence requirements.

Implementation, validation, visual review, release review, and human acceptance are separate responsibilities. A role reports its result through the inbox or handoff files and cannot silently promote work to `accepted`.
name: portable-ai-collaboration
description: Set up or operate a portable collaboration workflow that works across AI coding assistants for software and AI application development. Use for Vibe Coding, multi-session or multi-agent work, role boundaries, task handoffs, visible progress updates, blockers, reviews, rework, acceptance, and context recovery across different AI assistants. Do not add project files unless the user asks to initialize or adopt the workflow.
---

# Portable AI Collaboration

Turn short-lived AI conversations into a durable, evidence-driven project workflow. The human owns scope, consequential decisions, and acceptance.

## Choose the Smallest Mode

- **Solo:** one human plus one AI session; keep contract, status, tasks, decisions, and validation.
- **Review:** separate implementer and reviewer sessions for medium/high-risk changes.
- **Team:** planner, architect, implementer, and reviewer roles for parallel or long-running work.

One session should have one declared role. A new session may choose another role only after completing a handoff.

## Initialize

Only when the user explicitly asks to initialize or adopt the workflow:

1. Inspect existing project rules and state first.
2. Run `scripts/init_collaboration.py init <project-root>`.
3. Review generated `AI_COLLAB.md` and `.ai-collab/` files with the user.
4. Adapt commands, risks, acceptance criteria, and protected areas to the project. Never overwrite existing files automatically.

Use `scripts/init_collaboration.py check <project-root> --json` to inspect the scaffold without changing it.

## Session Protocol

At session start:

1. Read `AI_COLLAB.md`, `.ai-collab/STATUS.md`, `TASKS.md`, `DECISIONS.md`, and `VALIDATION.md` when present.
2. State role, locked project root, task ID, scope, current phase, and next action.
3. Resolve contradictions before editing.

During work, send visible updates at meaningful boundaries:

- `received`: task and scope understood.
- `inspecting`: evidence being gathered.
- `planned`: intended edits and checks are clear.
- `implementing`: files or systems being changed.
- `validating`: named checks running.
- `blocked`: exact cause, impact, attempts, and required decision.
- `complete`: changed items, evidence, limitations, and next action.

Do not send empty heartbeat messages. Update the durable files whenever the task state, decision, blocker, or validation evidence materially changes.

## Task State Machine

`backlog -> ready -> in-progress -> review -> accepted`

Alternative transitions:

- `in-progress -> blocked -> ready`
- `review -> rework -> in-progress`
- any active state -> `cancelled` by the human

An AI claim of completion moves a task to `review`, not `accepted`. Acceptance requires evidence and the authorized human or reviewer.

## Change And Issue Routing

Classify change impact as `local`, `module`, `architecture`, or `policy`. Architecture, public contracts, persistent data, authentication, permissions, privacy, production deployment, and destructive actions require explicit human approval before mutation.

Classify issues:

- `P0`: security, data loss, destructive risk, or work cannot safely continue. Stop immediately.
- `P1`: core objective or contract is broken. Finish only the current atomic safe step, then escalate.
- `P2`: non-blocking defect or evidence gap. Record and schedule.
- `P3`: improvement or observation. Record without interrupting current work.

## Handoff And Acceptance

Every handoff includes task ID, role, exact files/artifacts, what changed, evidence, unresolved risks, decisions needed, and one next action. Read `references/protocol.md` for task, handoff, blocker, and acceptance formats.

Validation must trace real data or control flow end to end when mocks could hide missing integration. Check stub returns, write/read key mismatches, unconnected dependency injection, dynamic string contracts, fallback behavior, and error paths.

## Safety

- Chat is not durable project memory; record decisions and evidence in files.
- Never expose secrets or copy proprietary project data into the reusable skill.
- Never let one AI silently approve its own consequential design and implementation.
- Do not create bureaucracy for trivial edits; scale review with risk.
- Do not modify, deploy, publish, delete, or send anything beyond explicit task authority.
