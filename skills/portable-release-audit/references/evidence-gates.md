# Evidence Gates

## Gate states

- `ready`: current required evidence exists for the exact target.
- `not-ready`: a required check failed or approval was rejected.
- `unknown`: evidence is missing, ambiguous, inaccessible, or stale.
- `not-applicable`: project rules explicitly exclude the gate.

Unknown is not ready.

## Common gates

1. Identity: exact path, source relationship, version, and hash are confirmed.
2. Scope and privacy: intended contents only; secrets, personal data, internal paths, logs, and proprietary material were reviewed.
3. Source/static: required tests, lint, type checks, scanners, and policy checks passed.
4. Dependencies and licenses: lockfiles, vulnerable dependencies, model/data licenses, and redistribution terms were reviewed.
5. Build: exact source and configuration produced the candidate for required targets.
6. Package integrity: archive structure, filenames, links, metadata, checksums, and expected files match.
7. Runtime: the exact installed/deployed candidate starts and critical paths work.
8. AI behavior, when applicable: prompt/model/config versions, evaluation set, failure modes, privacy boundaries, and fallback behavior were tested.
9. Human review: a named person approved the exact candidate and scope.
10. Delivery authority: the concrete publish, upload, send, deploy, or archive action was explicitly authorized.

## Freshness

A material change invalidates every downstream gate it can affect:

- Source, dependency, prompt, model, data, or asset changes invalidate build, runtime, evaluation, package, and hash evidence.
- Build configuration or signing changes invalidate package metadata, runtime, and hash evidence.
- Repacking invalidates archive checks and outer hash even when inner files appear unchanged.
- Approval for one path, version, or hash does not approve another.

Timestamps are supporting evidence, not identity proof when hashes or version identifiers are available.
