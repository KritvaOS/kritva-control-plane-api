# Governance

## Scope
This repository holds the public Control Plane API contract and a conformance suite. It holds no implementation. The Control Plane implementation stays private (kritva-program D-156). Community implementations live in separate repositories and may use the conformance suite.

## Ownership
The project owner owns this repository and approves contract versions. Code owners are listed in `.github/CODEOWNERS`. Program records (decisions, baseline, approvals) live in kritva-program and are never edited here.

## Roles
The Security Owner reviews the authentication and authorization boundary. This is the central program role SECURITY_OWNER (kritva-program D-032), not a separate role of this repository. Under the interim governance of D-047 that review is owner-held and is not independent review. An author or editor of a contract draft does not approve the security boundary. Interim assignment: the project owner (GitHub `dineshannayya`) holds every approval role for this repository for now: API owner (approves contract versions and compatibility changes), Security Owner, publication reviewer, and the answerer of the Gate 0 inputs on behalf of the RaaS team. This is owner-held, not independent review. Any later change of holder is made as an incremental update to this file and, where it affects program roles, a kritva-program decision.

## Status of the contract
No contract version exists. Any first draft is a 0.x proposal: not stable, not approved, no compatibility promise.

## Inputs before a first draft
A first draft is proposed only after these are gathered, in public-safe form: the capabilities the private implementation team requires the contract to express, the Security Owner's requirements for the authentication and authorization boundary, and the SDK client requirements. Nothing is copied from a private repository.

## Contract approval criteria
A version may be approved only when the proposal covers all of:

- A. Identity and versioning: how the contract and its resources are identified and versioned.
- B. Resource and operation model.
- C. Error contract: stable codes and their meaning.
- D. Authentication and authorization boundary: what the contract specifies and what stays with the implementation.
- E. Operation semantics: idempotency, timeout and cancellation, including what a client timeout does and does not prove.
- F. Conformance evidence: a conformance suite and its results against at least one implementation or a labelled MOCK.

## Approval sequence
1. Repository exists and its CI checks pass.
2. A draft proposal is opened as a pull request.
3. Private feasibility review by the implementation team (the outcome is recorded here without private detail). The review includes a run of the public conformance suite by the private implementation; its results are recorded here without private detail. A MOCK-only run is not enough for approval.
4. Security Owner review of the authentication and authorization boundary.
5. The API owner approves a version.
6. A kritva-program decision records the approval.
7. A public release tag is created (see VERSIONING.md).
8. Consumers, including the Kritva SDK, pin that tag and may then start dependent work.

Gaps recorded in [docs/approval-readiness-v0.1.md](docs/approval-readiness-v0.1.md) are closed before a version is approved (owner decision, 2026-11-28, kritva-program D-163). Until then the repository publishes drafts only.

The two gates are independent: technical approval of a contract version, and programme acceptance of any task that depends on it.
