---

## Shared protocol integration

Use `docs/phase-gates.md`, `docs/client-project-acceptance-protocol.md`, and `docs/release-closure-protocol.md` as the canonical evidence and closure model. Bind checks to the exact candidate ID, path, version, hash, environment, device, and timestamp.

Keep resource, build, runtime, device, visual, privacy, transformation, and human evidence separate. A passing static check or old hash never proves the current candidate is deliverable.
name: portable-release-audit
description: Audit an exact software, AI application, model bundle, directory, ZIP, TAR, wheel, JAR, or other delivery candidate for identity, integrity, package safety, metadata, evidence freshness, human approval, and delivery readiness. Use before sharing, publishing, deploying, archiving, or accepting an artifact. Default to read-only; never build, sign, upload, send, delete, replace, or release without explicit authorization.
---

# Portable Release Audit

Make claims about one exact target. Evidence from source code, another build, an earlier hash, or a sibling package never transfers automatically.

## Workflow

1. Confirm the exact candidate path and intended action.
2. Read applicable delivery, security, privacy, build, signing, and publication rules.
3. Run `scripts/inspect_candidate.py <candidate> --hash --json` for files, or omit `--hash` for directories.
4. Evaluate gates in `references/evidence-gates.md`. Record target, version/hash, check, timestamp, result, scope, and limitations.
5. Mark downstream evidence stale after any material source, dependency, configuration, model, asset, packaging, or signing change.
6. Report every required gate as `ready`, `not-ready`, `unknown`, or `not-applicable`. Unknown is not ready.
7. Separate audit from action. Publishing, uploading, sending, deployment, signing, deletion, replacement, and archival each require explicit authority.

## Required Report

- Exact candidate path, kind, size, modification time, and SHA-256 when calculated.
- Package contents, unsafe paths, links, duplicate entries, suspicious compression ratio, and embedded metadata where applicable.
- Source/candidate relationship and whether identity is confirmed.
- Evidence table with freshness and exact target.
- Privacy, secret, license, dependency, build, runtime, human-review, and delivery-authority gaps.
- Overall disposition: `not-ready`, `ready-for-human-validation`, `ready-for-authorized-delivery`, or `unknown`.
- Exactly one next action.

`ready-for-authorized-delivery` means evidence is complete; it does not authorize delivery.

## Safety

- Inspection is read-only and never extracts archives.
- Reject archive traversal paths and report links or duplicate names for manual review.
- Do not print credentials, keys, tokens, private certificates, or sensitive file contents.
- Do not use broad globs or unresolved variables as candidate paths.
- Do not claim runtime, security, privacy, licensing, or human approval from a manifest alone.
