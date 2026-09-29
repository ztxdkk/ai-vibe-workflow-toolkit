# AI Vibe Workflow Toolkit

> A file-based delivery control plane for AI-assisted client development.

This toolkit coordinates role-scoped work, durable inbox handoffs, persistent project state, parallel change boundaries, phase-gated validation, runtime and device evidence, release closure, and opt-in work records for coding assistants that can read project files.

It is not a prompt collection or an autonomous multi-agent platform. It does not route models, transport messages, access production systems, upload candidates, or grant delivery authority.

## Protocol documents

- [Role-based workflow](docs/role-based-workflow.md)
- [Inbox protocol](docs/inbox-protocol.md)
- [Parallel development protocol](docs/parallel-development-protocol.md)
- [Phase gates](docs/phase-gates.md)
- [Client project acceptance](docs/client-project-acceptance-protocol.md)
- [Release closure](docs/release-closure-protocol.md)

The four Skills remain the implementation units: project recovery, AI collaboration, release audit, and work evidence. The shared documents define the fields and evidence boundaries so the Skills do not create incompatible workflows.

[![Tests](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml)
[![Skills](https://img.shields.io/badge/Skills-4-0A7B83)](skills/)
[![Dependencies](https://img.shields.io/badge/Runtime_Dependencies-0-2F855A)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Turn disposable AI coding chats into a recoverable, traceable, and reviewable engineering workflow.**

The toolkit works across file-capable AI coding assistants such as Codex, Claude Code, Cursor, and Gemini CLI. It preserves project state, task boundaries, progress, decisions, validation evidence, release checks, and opt-in work records in durable files.

[中文主页](README.md) · [Architecture](docs/architecture.md) · [Example](examples/support-summary-assistant/) · [Generic prompt](docs/generic-bootstrap-prompt.md)

## Problems It Addresses

| Common failure | Toolkit response |
| --- | --- |
| Context disappears between sessions | Recover rules, status, manifests, version identity, and current evidence |
| Users see only “working” | Report inspecting, implementing, validating, and blocked phases |
| An AI approves its own work | Separate implementation, review, human acceptance, and delivery authority |
| Tests pass while integration is incomplete | Trace real data flow, fallback behavior, and error paths |
| A package looks ready but its identity is unclear | Audit the exact directory or archive and invalidate stale evidence |
| Work reports become command logs | Capture outcomes and judgment only after an explicit request |

## Included Skills

| Skill | Purpose |
| --- | --- |
| `portable-project-state` | Read-only state recovery and contradiction handling |
| `portable-ai-collaboration` | Task states, progress, roles, handoffs, and acceptance |
| `portable-release-audit` | Exact-target package and evidence audit |
| `portable-worklog` | Opt-in work records, reports, and handoffs |

This repository contains collaboration protocols and deterministic helpers. It is not an autonomous multi-agent runtime, model router, or deployment platform.

## Quick Start

```bash
git clone https://github.com/ztxdkk/ai-vibe-workflow-toolkit.git
cd ai-vibe-workflow-toolkit
mkdir -p ~/.codex/skills
cp -R skills/portable-* ~/.codex/skills/
```

Then ask a skill-aware assistant:

```text
Use $portable-project-state to recover the verified state of this project.
Use $portable-ai-collaboration to initialize a solo workflow after inspecting existing rules.
```

Any file-capable assistant can instead read the relevant `SKILL.md`, `references/`, and the [generic bootstrap prompt](docs/generic-bootstrap-prompt.md).

## Workflow

```mermaid
flowchart LR
    A[Recover state] --> B[Lock scope]
    B --> C[Implement with progress]
    C --> D[Validate exact target]
    D --> E{Human or independent review}
    E -->|Rework| C
    E -->|Accepted| F[Audit candidate]
    F --> G[Authorized delivery]
```

## Test

The repository has no third-party runtime dependencies:

```bash
python3 -m unittest discover -s tests -v
```

Six tests run on Python 3.10 and 3.12 through GitHub Actions.

## Safety

The toolkit never grants itself repository, network, production, upload, deletion, or delivery authority. Do not commit employer data, credentials, internal paths, private logs, or historical work records. Read [SECURITY.md](SECURITY.md) before adopting it in a sensitive environment.

## License

[MIT](LICENSE)
