# Contributing

Contributions should keep the toolkit usable across AI coding assistants, dependency-light, and safe by default.

## Before Opening a Pull Request

1. Do not include employer-specific data, private paths, credentials, real work records, or proprietary examples.
2. Keep `SKILL.md` concise and move detailed formats into one-level `references/` files.
3. Use deterministic scripts only where repeated or fragile logic benefits from them.
4. Preserve read-only defaults and explicit authorization boundaries.
5. Add or update standard-library tests for behavior changes.
6. Run:

```bash
python3 -m unittest discover -s tests -v
```

## Skill Structure

Each skill must contain:

```text
skill-name/
├── SKILL.md
├── agents/openai.yaml
├── scripts/       # optional
└── references/    # optional
```

The skill directory and frontmatter `name` must match. Descriptions must explain both capability and trigger conditions. `agents/openai.yaml` should include a short display name, a 25-64 character description, and a default prompt that explicitly invokes `$skill-name`.

## Pull Request Notes

Describe the problem, exact behavior change, validation evidence, compatibility impact, and any limitation not covered by tests.
