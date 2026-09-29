# Security and Privacy

## Supported Scope

The toolkit is a local workflow and inspection project. It does not provide authentication, secret storage, sandboxing, network isolation, or production deployment controls.

## Do Not Commit

- API keys, access tokens, passwords, cookies, private keys, or certificates.
- Employer source code, internal documents, customer data, private URLs, or proprietary prompts.
- Personal work ledgers, historical reports, raw chats, or machine-specific absolute paths.
- Generated archives or delivery candidates that have not passed an independent scope review.

## Operational Boundaries

- Read-only inspection does not prove security, privacy, licensing, runtime behavior, or human approval.
- Treat external writes, production access, uploads, deployments, deletion, and publication as separate actions requiring explicit authority.
- Start a fresh worklog directory for every employer or isolated environment.
- Configure exclusion terms before recording work in a sensitive environment.
- Review archive path traversal, links, duplicate entries, and unexpectedly high compression ratios before extraction.

## Reporting a Vulnerability

Do not include real secrets or private employer data in a public issue. Open a minimal GitHub issue describing the affected component and a safe reproduction, or contact the repository owner through the private contact method listed on their GitHub profile.
