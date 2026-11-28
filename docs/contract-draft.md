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

`spec` is a typed envelope around an opaque payload: `type`, `schema_version` and `payload`. This draft does not define the payload contents, who owns the specification schema, or the values of `type` and `schema_version`. These are open (section 10).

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

Codes (proposed): `UNAUTHENTICATED` (auth), `CREDENTIAL_EXPIRED` (auth), `PERMISSION_DENIED` (authz), `JOB_NOT_FOUND` (client), `INVALID_REQUEST` (client), `INVALID_STATE` (conflict), `IDEMPOTENCY_CONFLICT` (conflict), `UNAVAILABLE` (unavailable), `INTERNAL` (internal). The three authentication and authorization distinctions are confirmed requirements; the rest of the list is a proposal. A client treats an unknown code by its category and `retryable` flag.

`retryable` states whether the same request may be retried unchanged. Decision D7: a service may return `JOB_NOT_FOUND` instead of `PERMISSION_DENIED` where revealing the Job's existence would leak information.

## 7. Idempotency (proposal)

Submit carries an idempotency key. The same key with the same request returns the same Job; the same key with a different request is `IDEMPOTENCY_CONFLICT`. Key scope, lifetime and replay behaviour after expiry are not provided and are open. A client must not automatically retry a state-changing operation that has no idempotency key.

## 8. Cancellation and timeout

A client timeout or cancellation of its own call does not prove that the remote operation did or did not happen, and never implies rollback. After a timeout on submit, a client retries with the same idempotency key or reads the Job.

## 9. Authentication and authorization boundary (confirmed requirements only)

- The contract lets a client present a credential from an injected credential provider. No authentication mechanism is named.
- The service decides authorization. Client-side checks are advisory and never replace it. The contract specifies no policy.
- Authentication failure, expired credential and authorization denial are distinct, stable error classes.
- Authorization headers, tokens and sensitive payload fields are never logged or echoed.
- Transport is encrypted.

Not provided and not drafted: authentication mechanism classes, token audience and scope, per-request credential supply and expiry handling, the minimum TLS version, the list of sensitive fields.

## 10. Draft decisions and remaining open items

Accepted by the project owner (dineshannayya, interim, 2026-11-28) as draft decisions. They are not approval of a contract version.

- D1 Job and Run: v0.1 has Job only; Run as a separate public resource is deferred.
- D2 Job specification: the typed envelope around an opaque payload is accepted for v0.1.
- D3 Lifecycle: the states and transitions in section 4, including `CANCEL_REQUESTED` and the cancellation race.
- D4 Idempotency: same key and same request returns the same Job; same key and a different request is `IDEMPOTENCY_CONFLICT`.
- D5 HTTP binding: versioned path `/v0.1`, no discovery endpoint.
- D6 Result: inline envelope.
- D7 `JOB_NOT_FOUND` may stand in for `PERMISSION_DENIED`.

Remaining open (not decided, so not drafted):

1. Who owns the job specification schema, and the values of `type` and `schema_version`.
2. Idempotency key scope, lifetime and replay after expiry.
3. Authentication mechanism classes, token audience and scope, per-request credential supply and expiry handling, the minimum TLS version, the sensitive-field list (Security Owner).
4. Tenancy, pagination, rate limits, events and audit events (deferred or not provided).
