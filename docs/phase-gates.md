# Phase Gates

The phase is the single project-level progress coordinate. `PROJECT_STATUS.md` is the source of truth; chat, local caches, and stale reports cannot advance a phase.

## State machine

```text
discovery -> specification -> resource-preflight -> implementation
-> static-validation -> runtime-validation -> device-validation
-> visual-review -> release-audit -> human-acceptance -> archived
```

Exception states are `blocked`, `rework`, `cancelled`, and `stale`.

## Gate contract

Each phase records entry conditions, allowed roles, inputs, required evidence, automated checks, manual checks, failure transition, and next-phase condition.

## Non-equivalence rules

```text
file-exists != resource-in-package
compiles != runtime-visible
node-exists != user-visible
control-exists != hit-area-correct
automated-pass != device-pass
device-pass != visual-pass
visual-pass != release-audit-pass
review-approved != archived
```

## Evidence statuses

Use `observed`, `automated-pass`, `runtime-pass`, `device-pass`, `visual-pass`, `human-approved`, `blocked`, `not-proven`, `stale`, or `inferred`. A missing check is not a pass.

## Device independence

Phone and tablet evidence has separate device identifiers, screenshots, parameters, and conclusions. One device cannot inherit another device's pass result.

## Candidate identity

Evidence binds to a candidate ID, version, path, hash, environment, and timestamp. When the candidate or formal resources change, old runtime or visual evidence becomes `stale` until re-run.
