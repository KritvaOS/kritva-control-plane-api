# Kritva Control Plane API

> Public, versioned API contract and conformance suite for the KritvaOS Control Plane. Status: 0.x proposal, not stable.

| Property | Value |
|---|---|
| Project | KritvaOS |
| Repository | `KritvaOS/kritva-control-plane-api` |
| Repository Type | Contract and conformance suite |
| Visibility Class | PUBLIC (owner decision, 2026-11-28; recorded in kritva-program D-162) |
| GitHub Setting | PUBLIC (observed 2026-11-28) |
| Lifecycle Status | PLANNING |
| Repository Owner | Project owner |
| Architecture | [GOVERNANCE.md](GOVERNANCE.md) (scope and approval process) and the v0.1 DRAFT in [docs/contract-draft.md](docs/contract-draft.md) |
| Milestones | None. Registered as workstream CONTROL_PLANE_API without tasks, baseline weight or milestones (D-162) |
| Tasks | None. No task, baseline or credit exists for this repository |
| Acceptance Criteria | None yet. Contract approval criteria are listed in [GOVERNANCE.md](GOVERNANCE.md) |
| Status Reporting | None yet. This repository is not in the repo-pipeline until its CI checks exist |
| License | [LICENSE](LICENSE) (Apache-2.0) |

## Purpose and Scope

This repository will hold the public, versioned contract of the KritvaOS Control Plane API and a conformance suite that any implementation can run against itself. It contains no implementation. The Control Plane implementation is private and is not part of this repository (kritva-program D-156 and D-162). Nothing from the private implementation repository is copied here.

The contract is a 0.x proposal. It is not stable, not approved and carries no compatibility promise. A v0.1 draft exists but no contract version is approved or released.

## Position in the KritvaOS Ecosystem

```text
Applications
    |
Kritva SDK  --- consumes an approved, tagged contract release from this repository
    |
Control Plane API contract (this repository)
    |
Control Plane implementations (private RaaS implementation; community implementations in separate repositories)
```

## Architecture

The Gate 0 inputs are Provided. A first draft, [docs/contract-draft.md](docs/contract-draft.md), proposes a Job resource with four operations. It is a DRAFT, 0.x proposal, not approved and with no stability guarantee; its accepted draft decisions and remaining open items are listed in the document.

## Documents to Read First

1. [AGENTS.md](AGENTS.md): contributor and agent rules
2. [GOVERNANCE.md](GOVERNANCE.md): scope, ownership and the contract approval process
3. [REQUIREMENTS.md](REQUIREMENTS.md): readiness checklist and client requirements
4. [VERSIONING.md](VERSIONING.md): how contract versions are numbered and released
5. [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute
6. [SECURITY.md](SECURITY.md): vulnerability reporting and security rules
7. [docs/approval-readiness-v0.1.md](docs/approval-readiness-v0.1.md): assessment of the v0.1 DRAFT against the approval criteria (not an approval)
8. [docs/open-inputs-v0.1.md](docs/open-inputs-v0.1.md): proposed answers to the open inputs (unconfirmed)

## Repository Structure and File Responsibilities

- `README.md`, `AGENTS.md`, `GOVERNANCE.md`, `VERSIONING.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`: governance and project documents.
- `.github/`: code owners, pull request template and the CI workflows.
- `scripts/` and `tests/`: repository checks (README standard, relative links, commit messages).
- `docs/contract-draft.md`, `api/v0.1/openapi.yaml` and `schemas/`: the v0.1 DRAFT proposal, not approved, no stability guarantee. `docs/` also holds the Gate 0 inputs.
- `conformance/`, `scripts/validate_fixtures.py`: DRAFT fixtures and an offline validator for the draft schemas and lifecycle ([conformance/README.md](conformance/README.md)). It also holds a labelled MOCK service and a semantic runner for the draft.

## Tool and Development Workflow

Run `make help` to list the targets. Run `make preflight` before pushing: it runs the checks that CI runs. Python 3.12 or newer with the standard library is enough; no dependencies are installed.

## Dependencies

None. The repository checks use only the Python standard library.

## Milestones and Planning

There are no milestones. This repository is registered as workstream CONTROL_PLANE_API (D-162) with no tasks, no baseline weight and no credit. The Kritva SDK task KOS-SDK-004 may start only after a tagged contract release exists here.

## Tasks and Acceptance

No tasks and no acceptance criteria exist yet. A contract version is accepted only through the process in [GOVERNANCE.md](GOVERNANCE.md).

## Status Reporting

This repository reports no status yet. A repo-pipeline entry is added in kritva-program only after the CI checks below exist and pass.

## Validation

CI runs `readme-check`, `commit-message-check`, `secret-scan`, `fixtures-check` and `mock-conformance` on pull requests. They check the README against the Kritva README standard, that commits carry no AI session trailers, and that no secret is committed. A passing check does not show that a contract is correct or approved.

## Git Workflow

Work on a branch and open a pull request; do not push to main. Use `type(scope): summary` and exactly one `Task:` or `Tasks:` footer. Use `Tasks: None (reason)` only for docs and chore commits. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Safety and Security

The contract and conformance suite never contain credentials, tokens, private keys, production data or personal data. Examples use fake values. A conformance pass is not a security or safety validation of an implementation. See [SECURITY.md](SECURITY.md).

## Release and Versioning

No release exists. Contract versions follow [VERSIONING.md](VERSIONING.md). A release is a git tag created only after the contract approval process completes.

## Ownership and Governance

The project owner decides scope, contract approval and releases. AI agents provide advice and evidence only. See [GOVERNANCE.md](GOVERNANCE.md). Program decisions are recorded in kritva-program.

## Related Repositories

- `KritvaOS/kritva-program`: central decisions, baseline and status (D-162 registers this repository).
- `KritvaOS/kritva-sdk`: the Python SDK that will consume an approved contract release.

## License

Apache-2.0. See [LICENSE](LICENSE).
