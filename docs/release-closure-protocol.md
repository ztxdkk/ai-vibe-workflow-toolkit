# Release Closure Protocol

Approval is not archive completion. A release candidate must pass each applicable gate and retain its evidence.

```text
candidate-identity -> static-check -> resource-check -> build-check
-> runtime-check -> device-check -> privacy-check -> transformation
-> post-transformation-check -> final-human-review -> archive
```

Each candidate records path, version or batch, source, creation time, SHA-256, checks, remediation, transformed hash, post-transformation checks, human decision, and archive path.

## Evidence record schema

An optional `<candidate>.evidence.json` sidecar uses this compact structure:

```json
{
  "candidate_id": "CANDIDATE-001",
  "version": "1.0.0",
  "candidate_sha256": "<sha256 of the exact candidate>",
  "evidence": [
    {
      "kind": "runtime",
      "candidate_id": "CANDIDATE-001",
      "version": "1.0.0",
      "timestamp": "2026-09-29T10:00:00Z",
      "result": "observed"
    },
    {
      "kind": "visual",
      "candidate_id": "CANDIDATE-001",
      "version": "1.0.0",
      "timestamp": "2026-09-29T10:05:00Z",
      "device": "phone",
      "orientation": "landscape",
      "result": "visual-pass"
    }
  ]
}
```

The audit script checks candidate hash, candidate/version references, required record fields, and duplicate device/orientation evidence. It does not claim that the records themselves prove runtime or human acceptance.

## Non-transfer rules

- An old hash cannot prove a new candidate.
- A sibling path cannot prove the current path.
- Review approval does not skip release checks.
- Generated output does not prove runtime behavior.
- Automated tests do not replace device or human review.

## Authority

`release-reviewer` reports readiness and unresolved evidence. Only `human-owner` can authorize distribution or delivery. If a required gate is unavailable, the candidate remains `blocked` or `not-proven`.
