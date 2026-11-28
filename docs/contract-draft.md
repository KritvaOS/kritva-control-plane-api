# Control Plane API Contract, v0.1 Draft

Status: DRAFT, PROPOSAL, NOT APPROVED. Draft decisions D1 to D7 in section 10 were accepted by the project owner (dineshannayya, interim, 2026-11-28); accepting a draft decision is not approval of a contract version. This is a 0.x proposal. It is subject to change and carries no stability or compatibility guarantee. Passing schema validation does not establish approval or runtime conformance. Approval of a contract version is a separate step under [GOVERNANCE.md](../GOVERNANCE.md).

Basis: the confirmed Gate 0 inputs in [capability-statement.md](capability-statement.md) and [auth-boundary-requirements.md](auth-boundary-requirements.md). Only what those inputs require is drafted. Every other choice below is a proposal marked as such, and every unresolved point is listed in section 10.

This document is the authoritative statement of semantics (lifecycle, cancellation, idempotency, errors). [api/v0.1/openapi.yaml](../api/v0.1/openapi.yaml) describes one proposed HTTP binding of those semantics; method and path choices are proposed bindings, not confirmed requirements.

## 1. Scope

Included: the Job resource and four operations: submit, get status, cancel, get result. Excluded by the confirmed inputs: the private implementation, billing and booking, the authorization policy engine, credential issuance and secret management, private data and deployment schemas, RaaS internal services.

Deliberately not drafted: collections and listing (pagination is deferred), update and delete, rate limits, events (clients poll the status operation), tenancy, audit events, a discovery endpoint.

## 2. Versioning (proposal)

The contract carries a version string. In the HTTP binding the version is a path prefix (`/v0.1`). No discovery endpoint is proposed for v0.1. A 0.x version promises nothing about compatibility.

## 3. Job resource (proposal)

A Job has: `job_id` (opaque string assigned by the service), `state`, `created_at`, `updated_at` (RFC 3339 timestamps), and `spec`.

`spec` is a typed envelope around an opaque payload: `type`, `schema_version` and `payload`. This draft does not define the payload contents or any concrete `type` value; a payload's schema is owned by whoever defines that `type` and is registered through this repository's governance outside v0.1. Accepted input R3: `type` is 1 to 128 characters matching `^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$`, and `schema_version` matches `^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$` (no leading zeros). An unknown `type` is `UNSUPPORTED_SPEC_TYPE`; a known `type` with an unsupported `schema_version` is `UNSUPPORTED_SPEC_VERSION`.

Decision D1: v0.1 has no Run resource. Job is the only public resource. A Run as a separate public resource is deferred.

## 4. Lifecycle (proposal)

States: `ACCEPTED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, and optionally `CANCEL_REQUESTED`.

Transitions: `ACCEPTED` to `RUNNING`; `RUNNING` to `SUCCEEDED` or `FAILED`; `ACCEPTED` or `RUNNING` to `CANCEL_REQUESTED`; `CANCEL_REQUESTED` to `CANCELLED`, `SUCCEEDED` or `FAILED`. `SUCCEEDED`, `FAILED` and `CANCELLED` are terminal. `CANCEL_REQUESTED` is part of the draft. A service that completes cancellation synchronously may go straight to `CANCELLED`.

A cancellation request does not guarantee `CANCELLED`. If the Job completes before the cancellation takes effect, it moves from `CANCEL_REQUESTED` to `SUCCEEDED` or `FAILED`, that outcome stands, and the cancel operation reports the Job's current state (decision D3).

## 5. Operations (semantics)

- Submit: creates a Job from a `spec` and returns the Job in state `ACCEPTED`. Requires an idempotency key (section 7).
- Get status: returns the Job. Clients poll this operation; there is no event interface in v0.1.
- Cancel: requests cancellation of a non-terminal Job. Cancelling a terminal Job is not an error; it returns the Job unchanged. Cancel is a request and not a guarantee.
- Get result: returns the result of a Job in `SUCCEEDED`. The result is an envelope of the same shape as `spec` (`type`, `schema_version`, `payload`). Decision D6: the result is returned inline as the envelope; a reference to a separate resource is not drafted. Requesting the result of a Job that is not `SUCCEEDED` is an error (`INVALID_STATE`).

## 6. Errors (proposal)

Every error has `code`, `category`, `retryable`, `correlation_id` and `message`. The message is safe: it carries no credential, token or sensitive payload and nothing the caller is not entitled to know.

Categories (proposed): `auth`, `authz`, `client`, `conflict`, `unavailable`, `internal`.

Codes (proposed): `UNAUTHENTICATED` (auth), `CREDENTIAL_EXPIRED` (auth), `PERMISSION_DENIED` (authz), `JOB_NOT_FOUND` (client), `INVALID_REQUEST` (client), `INVALID_STATE` (conflict), `IDEMPOTENCY_CONFLICT` (conflict), `UNSUPPORTED_SPEC_TYPE` (client), `UNSUPPORTED_SPEC_VERSION` (client), `UNAVAILABLE` (unavailable), `INTERNAL` (internal). The three authentication and authorization distinctions are confirmed requirements; the rest of the list is a proposal. A client treats an unknown code by its category and `retryable` flag. An unknown job `type` is `UNSUPPORTED_SPEC_TYPE`; a known `type` with an unsupported `schema_version` is `UNSUPPORTED_SPEC_VERSION` (accepted input R3). The error `correlation_id` is service-generated, opaque and non-sensitive, and a client-supplied identifier is never evidence of identity or authorization (S11). `INVALID_REQUEST` also covers a duplicate JSON object key in the request body.

`retryable` states whether the same request may be retried unchanged. Decision D7: a service may return `JOB_NOT_FOUND` instead of `PERMISSION_DENIED` where revealing the Job's existence would leak information.

## 7. Idempotency (proposal)

Submit carries an idempotency key of 1 to 255 characters. Scope: the authenticated principal plus the operation (submit); principal identity when credentials rotate must still be defined by the implementation.

Retention (accepted input R1): a service MUST retain an idempotency record for at least 24 hours counted from initial acceptance of the request, not from the last replay, and MUST NOT silently expire it earlier. The implementation MUST document its actual retention period, which is not provided here. Clients MUST NOT rely on idempotency after 24 hours; after expiry, reuse of a key may create a new Job.

Equivalence (accepted input R2): two requests are the same when the operation, the authenticated principal and the parsed JSON value of the request body are the same. Object member order is ignored; array order is significant; strings compare exactly; a missing field and an explicit `null` are distinct; a duplicate object key rejects the request (`INVALID_REQUEST`). Numbers compare by their RFC 8785 (JSON Canonicalization Scheme) form, so `1`, `1.0` and `1e0` are equal. Raw body byte equality is not required.

The same key with the same request returns the original Job; the same key with a different request is `IDEMPOTENCY_CONFLICT`. A client must not automatically retry a state-changing operation that has no idempotency key.

## 8. Cancellation and timeout

A client timeout or cancellation of its own call does not prove that the remote operation did or did not happen, and never implies rollback. After a timeout on submit, a client retries with the same idempotency key or reads the Job.

## 9. Authentication and authorization boundary (confirmed requirements only)

- The contract lets a client present a credential from an injected credential provider. Accepted input O4: a bearer-style access credential in the `Authorization` header; how it is obtained is outside the contract; other mechanism classes may be supported in addition; no product or protocol is named.
- Accepted input O5: a credential is bound to the service audience; the service decides authorization; the credential must let the service separate read operations (status, result) from state-changing ones (submit, cancel); scope names are not defined in v0.1.
- Accepted input O6: the client presents its credential on every request. On `CREDENTIAL_EXPIRED` it may obtain a fresh credential and retry once, subject to the operation's idempotency semantics, reusing the same idempotency key for submit. `PERMISSION_DENIED` is never retried automatically; `UNAUTHENTICATED` needs an explicit retry policy.
- The service decides authorization. Client-side checks are advisory and never replace it. The contract specifies no policy.
- Authentication failure, expired credential and authorization denial are distinct, stable error classes.
- Accepted input O8: credentials, authorization headers and tokens are never logged or echoed (always secret); specification and result payloads and potentially identifying metadata are sensitive by default and not logged in full; job ID, state, timestamps, error metadata and correlation ID are operational metadata, subject to access control and an approved logging policy.
- Transport is encrypted. Accepted input O7: TLS 1.2 or newer; plaintext HTTP is not conforming; TLS 1.3 is a recommendation.

Accepted inputs S09 to S15 (2026-11-28):

- S09 Expiry is decided by the service only. A client may refresh early but never rejects a credential on its own clock and never assumes the service's skew tolerance, which is implementation-defined and documented.
- S10 v0.1 defines no general nonce or timestamp request signing. State-changing operations use the idempotency mechanism, which limits duplicate processing only within its scope and retention and does not prevent all replay or credential theft. This limitation is accepted for the v0.1 threat model; later versions may add stronger protection.
- S11 See section 6: the correlation ID is service-generated and never evidence of identity.
- S12 A revoked credential yields `UNAUTHENTICATED` and no revocation reason is exposed. The implementation MUST document its maximum revocation propagation delay; the value is not provided and must be bounded and accepted by the Security Owner before contract approval.
- S13 Authentication failures do not reveal whether a principal exists. Where `JOB_NOT_FOUND` stands in for `PERMISSION_DENIED`, the HTTP status, error code, schema and message are the same as for a truly missing Job, and implementations avoid deliberately distinguishable lookup paths.
- S14 No retention period is mandated. Logging follows the three data classes in this section; the implementation documents its logging and retention policy, who may access retained logs and how they are deleted or expire.
- S15 A conforming client validates the certificate chain, hostname and validity and offers no option to disable verification in normal operation. A development-only override, if ever supported, is explicit, opt-in, clearly unsafe and never the default.

Still NOT PROVIDED: the implementation's actual idempotency retention period, revocation propagation maximum, clock-skew tolerance and log retention period; concrete audience and scope identifiers; any credential issuer or issuance mechanism; any nonce or timestamp replay mechanism.

## 10. Draft decisions and remaining open items

Accepted by the project owner (dineshannayya, interim, 2026-11-28) as draft decisions. They are not approval of a contract version.

- D1 Job and Run: v0.1 has Job only; Run as a separate public resource is deferred.
- D2 Job specification: the typed envelope around an opaque payload is accepted for v0.1.
- D3 Lifecycle: the states and transitions in section 4, including `CANCEL_REQUESTED` and the cancellation race.
- D4 Idempotency: same key and same request returns the same Job; same key and a different request is `IDEMPOTENCY_CONFLICT`.
- D5 HTTP binding: versioned path `/v0.1`, no discovery endpoint.
- D6 Result: inline envelope.
- D7 `JOB_NOT_FOUND` may stand in for `PERMISSION_DENIED`.

Accepted by the owner on 2026-11-28 as draft inputs (see [open-inputs-v0.1.md](open-inputs-v0.1.md)): O1 to O8, R1 to R3 and S09 to S15. Still open (not decided, so not drafted):

1. The implementation values listed as NOT PROVIDED in section 9 (they come from the implementation team and the Security Owner and must be bounded before approval).
2. Principal identity under credential rotation for idempotency scope.
3. Tenancy, pagination, rate limits, events and audit events (deferred or not provided).
