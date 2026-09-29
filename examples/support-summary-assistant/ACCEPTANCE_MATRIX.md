# Acceptance Matrix

| Layer | Required evidence | Pass owner | Missing evidence means |
|---|---|---|---|
| contract | schema and failure policy | validator | not-proven |
| data-flow | redaction precedes provider access | validator | blocked |
| runtime | approved provider trace and error path | validator | blocked |
| device | independent device record when applicable | visual-reviewer | not-proven |
| human | final decision and authority | human-owner | not accepted |
