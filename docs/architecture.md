# Architecture

## Goal

The toolkit adds durable coordination and evidence around AI-assisted development. Its project files and standard-library helpers can be used across different models, IDEs, message transports, and coding assistants.

## Six Layers

```text
Project identity and recovery
        ↓
Role and inbox coordination
        ↓
Parallel work boundaries
        ↓
Phase-gated validation
        ↓
Client runtime and device evidence
        ↓
Release closure and opt-in work evidence
```

### Project identity and recovery

`portable-project-state` inspects the exact project root, applicable rules, status candidates, manifests, version-control identity, and recent files. Its first pass is read-only. It labels evidence instead of turning inference into completion.

### Role and inbox coordination

`portable-ai-collaboration` supports three modes:

- `solo`: one human and one active AI role.
- `review`: implementation and review occur in separate sessions.
- `team`: planner, architect, implementer, and reviewer roles can coordinate long-running work.

The durable state is intentionally small:

```text
AI_COLLAB.md
.ai-collab/STATUS.md
.ai-collab/TASKS.md
.ai-collab/DECISIONS.md
.ai-collab/VALIDATION.md
```

Tasks move through `backlog -> ready -> in-progress -> review -> accepted`, with `blocked`, `rework`, and `cancelled` as explicit alternatives. AI completion enters review; it does not grant acceptance.

### Parallel work boundaries

Each task declares `include` and `exclude` paths. Overlapping active scopes are a conflict, not an invitation to silently overwrite. Implementation, validation, visual review, release review, and human acceptance remain separate.

### Phase-gated validation

The shared phase chain is `discovery -> specification -> resource-preflight -> implementation -> static-validation -> runtime-validation -> device-validation -> visual-review -> release-audit -> human-acceptance -> archived`. `PROJECT_STATUS.md` is the only project-level phase source.

### Client runtime and device evidence

Client acceptance separates resource inclusion, display constraints, runtime behavior, device evidence, and visual review. Phone and tablet conclusions are independent, and evidence binds to candidate identity, version, device, environment, and timestamp.

### Release closure

`portable-release-audit` treats every delivery candidate as an exact target. It inspects directories, files, ZIP-family archives, and TAR-family archives without extraction, and separates:

- candidate identity;
- privacy and intended scope;
- source/static checks;
- dependencies and licenses;
- build evidence;
- package integrity;
- runtime evidence;
- AI behavior evaluation, when relevant;
- human review;
- delivery authority.

Evidence from a previous hash or sibling path does not transfer.

### Work evidence

`portable-worklog` stores records outside the skill directory and only writes after an explicit user request. It converts verified facts into daily, weekly, monthly, meeting, or handoff material while preserving partial and blocked states.

## Evidence Model

Use the strongest source for each claim:

1. Explicit current human instruction or approval.
2. Exact machine state and target path.
3. Current status and directly linked validation evidence.
4. Source, manifests, artifacts, hashes, and version metadata.
5. Decisions and history.
6. Conversation memory or filename inference.

Useful evidence labels are `observed`, `automated-pass`, `runtime-pass`, `device-pass`, `visual-pass`, `human-approved`, `blocked`, `not-proven`, `inferred`, and `stale`.

## What This Is Not

- No autonomous agent spawning or model routing.
- No hidden memory service or remote database.
- No automatic production access, deployment, upload, or deletion.
- No claim that Markdown alone guarantees process compliance.

The host assistant must be able and willing to read project files and follow the protocol. Message transports must forward intermediate updates if users need live progress outside the host application.
