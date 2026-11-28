# Requirements and Contract Readiness

This document states what must be true before a first draft of the Control Plane API contract is proposed, and what a client such as the Kritva SDK needs from an approved contract. It is not the API design. It defines no resource, operation, field or error code.

The contract is a 0.x proposal. Nothing here is approved.

## 1. Gate 0: readiness checklist for a first draft

A first draft pull request may be opened only when each input exists in public-safe form. Record each in this repository as a short statement; never copy from a private repository.

| ID | Input | Source | Status |
|---|---|---|---|
| G0-01 | Capabilities the Control Plane must expose through the contract, at the level of user-visible needs | Project owner (interim RaaS API owner role), via [capability-statement.md](docs/capability-statement.md) | Provided (owner confirmed, publication review done, 2026-11-28) |
| G0-02 | Authentication and authorization boundary requirements | Security Owner (project owner, interim), via [auth-boundary-requirements.md](docs/auth-boundary-requirements.md) | Provided (owner confirmed, publication review done, 2026-11-28) |
| G0-03 | SDK client requirements (section 2 below) | Kritva SDK | Provided in this document |
| G0-04 | Statement of what stays outside the contract (implementation, policy, deployment) | Project owner | Provided in GOVERNANCE.md |
| G0-05 | Versioning and release rule | Project owner | Provided in VERSIONING.md |

The draft may start when G0-01 and G0-02 are provided. A missing input is recorded as missing, never assumed.

## 2. Client requirements (from the Kritva SDK)

These are requirements on the contract, written so any client can use them. They do not prescribe a wire format.

- CR-01 Version identification: a client can learn which contract version a service implements and refuse an unsupported one before sending a request.
- CR-02 Machine-readable contract: resources, operations and errors are defined in a form a client can validate against offline, without a running service.
- CR-03 Stable error codes: every error a client can receive has a stable code and a defined meaning; unknown codes are handled by a documented rule.
- CR-04 Transport independence: the contract states semantics separately from any one transport, so a client can use an injected transport.
- CR-05 Authorization boundary: the contract states what credentials a client presents and what the service decides. Client-side validation never substitutes for server authorization.
- CR-06 Idempotency: each operation states whether it is idempotent and how a client safely retries it.
- CR-07 Timeout and cancellation: each operation states what a client timeout or cancellation does and does not prove. A client timeout never implies the remote operation was rolled back.
- CR-08 No secret exposure: the contract does not require logging or echoing credentials or sensitive payloads, and defines which fields a client must redact.
- CR-09 Conformance evidence: the contract ships a conformance suite a client or implementation can run; mock results are labelled MOCK.
- CR-10 Compatibility rule: what counts as a breaking change is stated, so a client can pin a version.

## 3. Approval bar

A version is approvable only when the criteria A to F in GOVERNANCE.md are covered, each client requirement above is satisfied or explicitly declined with a reason, and the approval sequence in GOVERNANCE.md is complete.

## 4. Out of scope

Implementation, authorization policy implementation, deployment and operations, private design documents, any physical safety claim.

## 5. Provided is not approved

A Gate 0 input is Provided when the answerer confirmed it and the project owner completed the publication review (no private implementation detail is disclosed). Provided never means a contract version is approved; approval is a separate decision under GOVERNANCE.md.
