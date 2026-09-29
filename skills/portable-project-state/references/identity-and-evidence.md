# Identity and Evidence

## Evidence precedence

Use the strongest source for each claim:

1. Current explicit user instruction or approval.
2. Exact machine state and absolute target path.
3. Current project status and directly linked validation evidence.
4. Source, manifests, artifacts, version metadata, and version-control identity.
5. Decisions, history, and work logs.
6. Conversation memory or filename inference.

Status owns workflow intent; the filesystem owns what exists; an artifact owns its embedded metadata; a human owns approval. No single source is universally authoritative.

## Identity classes

- `active-worktree`: current editable project root corroborated by rules, manifests, repository identity, or status.
- `candidate`: an exact output proposed for review or delivery; approval does not transfer from another path or hash.
- `archived`: explicitly preserved immutable state with corroborating record; a folder name is insufficient.
- `unknown`: missing or contradictory evidence.

## Contradictions

1. Quote the conflicting claims and their sources.
2. Check whether a material change makes older evidence stale.
3. Run only read-only checks needed to discriminate.
4. Ask the human when both states remain plausible or changing state would be consequential.
5. Record the resolution only when update authority exists.

## Evidence labels

- `observed`: inspected now.
- `automated-pass`: named check passed on the exact target.
- `human-approved`: a human explicitly accepted the exact target and scope.
- `inferred`: indirect support; never sufficient for a completion gate.
- `stale`: predates a material change.
