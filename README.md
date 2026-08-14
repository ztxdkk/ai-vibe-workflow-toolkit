# AI Vibe Workflow Toolkit

[![Tests](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml)
[![Python 3](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Tool-neutral, file-based workflows for traceable AI-assisted software development.

AI coding sessions are fast but temporary. This toolkit keeps project state, task boundaries, decisions, validation evidence, and handoffs in durable files so work can continue across sessions, models, and machines.

[中文说明](README.zh-CN.md)

## What It Solves

- **Context loss:** recover verified project state instead of relying on chat memory.
- **Invisible progress:** report meaningful phases such as inspecting, implementing, validating, and blocked.
- **Self-approval:** separate implementation, review, human acceptance, and delivery authority.
- **Weak handoffs:** preserve exact targets, evidence, risks, decisions, and one next action.
- **Unverified delivery:** audit the exact directory or archive before publishing or sharing.
- **Unstructured growth:** capture work facts only when explicitly requested.

## Workflow

```mermaid
flowchart LR
    A[Recover project state] --> B[Define task and scope]
    B --> C[Implement with visible progress]
    C --> D[Validate exact target]
    D --> E{Human or reviewer decision}
    E -->|Rework| C
    E -->|Accepted| F[Audit delivery candidate]
    F --> G[Authorized delivery]
    D -. explicit request .-> H[Record work facts]
```

## Included Skills

| Skill | Purpose |
| --- | --- |
| `portable-ai-collaboration` | Task states, role boundaries, progress updates, decisions, handoffs, and acceptance |
| `portable-project-state` | Read-only project discovery, evidence ranking, contradiction handling, and safe resumption |
| `portable-release-audit` | Exact-target integrity, archive safety, evidence freshness, and delivery readiness |
| `portable-worklog` | Opt-in work records, reports, and cross-device handoff material |

The toolkit contains workflows and deterministic helpers. It is not an autonomous multi-agent runtime, a model router, or a deployment platform.

## Quick Start

### Codex or another skill-aware agent

```bash
git clone https://github.com/ztxdkk/ai-vibe-workflow-toolkit.git
mkdir -p ~/.codex/skills
cp -R ai-vibe-workflow-toolkit/skills/portable-* ~/.codex/skills/
```

Restart or refresh the agent, then try:

```text
Use $portable-project-state to recover this project's verified state.
Use $portable-ai-collaboration to initialize a solo workflow for this project.
```

### Any file-capable AI assistant

Give the assistant the relevant `SKILL.md` and referenced files, then use the [generic bootstrap prompt](docs/generic-bootstrap-prompt.md). The collaboration files are plain Markdown and do not require a specific model vendor.

### Initialize collaboration files

Run only after reviewing the target project and choosing to adopt the workflow:

```bash
python3 skills/portable-ai-collaboration/scripts/init_collaboration.py init /path/to/project
```

This creates missing files only and never overwrites existing ones:

```text
AI_COLLAB.md
.ai-collab/STATUS.md
.ai-collab/TASKS.md
.ai-collab/DECISIONS.md
.ai-collab/VALIDATION.md
```

See [`examples/support-summary-assistant`](examples/support-summary-assistant/) for a filled AI application example.

## Design Principles

1. Files, exact targets, and current evidence outrank conversation memory.
2. Use the smallest collaboration mode that matches the risk.
3. An AI implementation can enter review, but cannot silently grant its own acceptance.
4. Automated tests, human approval, and delivery authorization are separate gates.
5. External writes, deployments, uploads, deletions, and secret handling require explicit authority.
6. Work logging is opt-in, never automatic.

Read the [architecture](docs/architecture.md), [security model](SECURITY.md), and [contribution guide](CONTRIBUTING.md) for details.

## Test

The repository uses only the Python standard library:

```bash
python3 -m unittest discover -s tests -v
```

## Scope and Privacy

This repository contains reusable workflows, templates, and synthetic examples only. Do not commit employer data, source code, internal paths, credentials, private logs, or historical work records. Start a fresh worklog data directory in every new environment.

## License

[MIT](LICENSE)
