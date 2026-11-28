# Open Inputs for Approval, v0.1 (Proposals)

PROPOSALS O1 TO O8 ACCEPTED BY THE OWNER AS DRAFT INPUTS (2026-11-28); NOT AN APPROVED API REQUIREMENT; S09 TO S15 UNANSWERED.

The project owner (dineshannayya) accepted O1 to O8 as proposed on 2026-11-28, in the API owner role (O1, O2, O3, O5) and the Security Owner role (O4, O5, O6, O7, O8). Both roles are held by the owner, so this is owner-held interim approval, not independent review. Accepting a candidate does not settle what the row lists as open (for example the idempotency retention value and the request-equality rule). Original proposal notice:

PROPOSAL ONLY, UNCONFIRMED, NOT AN APPROVED API REQUIREMENT.

These candidate inputs were prepared by an AI agent at the project owner's request for review. They are proposed contract and security policies, not confirmed decisions. PROPOSED values and all example values express recommendations only. They do not authorize implementation, establish an API guarantee, satisfy Gate 0 or constitute Security Owner approval. No candidate becomes normative until the accountable role confirms it and it is recorded through the applicable governance process. A confirmed input still does not approve a contract version; approval is a separate step under [GOVERNANCE.md](../GOVERNANCE.md).

These items address the gaps in [approval-readiness-v0.1.md](approval-readiness-v0.1.md) (criteria A, B, D, E). The project owner (dineshannayya) holds every role for now, owner-held and not independent. The record must still say which role gives each confirmation, so each row names a role and has two separate fields: Owner disposition (ACCEPT, MODIFY, REJECT or DEFER) and Security review (PENDING, ACCEPTED, MODIFIED, REJECTED or NOT APPLICABLE). A general owner confirmation is not a security review.

## Proposals

| ID | Role | Input | Proposed answer | Basis | Owner disposition | Security review | Confirmed answer, by, date |
|---|---|---|---|---|---|---|---|
| O1 | API owner | API owner | Job specification: owner, `type`, `schema_version` (criterion B) | The API owner role owns the envelope. v0.1 defines no concrete `type` value and no payload schema. `type` is a stable identifier; a lowercase dotted syntax is a candidate and is not imposed unless the owner accepts it. `schema_version` is a string; `MAJOR.MINOR` is a candidate and may not suffice for every future compatibility need. A payload's schema is owned by whoever defines that `type`, registered through this repository's governance outside v0.1. Unknown `type` and known `type` with an unsupported `schema_version` are distinct failures; a proposed error code for an unknown type is `UNSUPPORTED_SPEC_TYPE`. | Draft decision D2. No public source names a payload owner. | ACCEPT (as proposed) | NOT APPLICABLE | Accepted as proposed. Open: `type` syntax, `schema_version` format and the unsupported-version code. Project owner (dineshannayya), interim, 2026-11-28 |
| O2 | API owner | API owner | Idempotency key scope, retention, expiry, equality (criterion E) | Candidate scope: authenticated principal plus operation (submit); principal identity and behaviour when credentials rotate must be defined. Retention: the owner must specify; 24 hours is one candidate value, and it creates a storage and operational obligation. Same key and same request returns the original Job; same key and a different request is `IDEMPOTENCY_CONFLICT`. After expiry, reuse may create a new Job, if that is the approved policy. Key length 1 to 255. Open: how request equality is decided (raw JSON bytes versus semantic equality). | Draft decision D4 and the draft binding. The 24-hour value and the equality rule are not from a public source. | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Open: retention value and request equality. Project owner (dineshannayya), interim, 2026-11-28 |
| O3 | API owner | API owner | Deprecation and breaking changes (criterion A) | 0.x: breaking changes are permitted, increment MINOR and are listed under a Breaking heading in CHANGELOG.md. 1.x: guarantees apply only after the owner approves a specific policy; "at least one MINOR release or 90 days, whichever is longer" is an explicit candidate, not a default commitment. Draft tags carry no compatibility promise. | VERSIONING.md (0.x promises nothing). The 1.x candidate is a new commitment. | ACCEPT (as proposed) | NOT APPLICABLE | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |
| O4 | Security Owner | Security Owner | Authentication mechanism classes (D, S01) | Candidate: a client presents a bearer-style access credential in the `Authorization` header, supplied by an injected credential provider. How it is obtained is outside the contract. Other mechanism classes may be supported in addition; no product or protocol is named. | SDK AC-002, draft binding placeholder. | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |
| O5 | API owner and Security Owner | API owner and Security Owner | Audience, scope, authorization (D, S02) | Distinguish three things. Credential audience: which service the credential is for; a candidate is that it is bound to the service. Authorization scope: which operations the caller may perform; a candidate is that it can separate read operations (status, result) from state-changing ones (submit, cancel), and scope names and the scope design are not settled and not defined in v0.1. Authorization decision: always made by the service. | SDK AC-003. Read and write separation is a security candidate. | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |
| O6 | Security Owner | Security Owner | Credential supply and expiry handling (D, S03) | The client presents its credential on every request. On `CREDENTIAL_EXPIRED` the client MAY obtain a fresh credential and retry the request once, subject to the operation's retry and idempotency semantics; for submit the same idempotency key MUST be reused. The service is authoritative on whether the original request was processed. `PERMISSION_DENIED` is never retried automatically. For `UNAUTHENTICATED`, an explicit retry policy is required; refresh is not assumed to be appropriate. | Confirmed distinct error classes (G0-02 S05). | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |
| O7 | Security Owner | Security Owner | Minimum TLS version (D, S07) | Candidate: TLS 1.2 or newer, plaintext HTTP not conforming. Whether TLS 1.3 preference is a requirement or a recommendation is for the Security Owner. | Confirmed baseline "encrypted transport" (G0-02). | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |
| O8 | Security Owner | Security Owner | Sensitive data classes (D, S06) | Three classes. Always secret: credentials, authorization headers, tokens; never logged or echoed. Sensitive by default: specification and result payloads and potentially identifying metadata; not logged in full. Operational metadata: job ID, state, timestamps, error metadata and correlation ID; subject to access control and an approved logging policy, and not declared universally non-sensitive because it can expose activity or become sensitive in combination. | SDK AC-002 and AC-005. The classes are a security candidate. | ACCEPT (as proposed) | ACCEPTED (owner-held, not independent) | Accepted as proposed. Project owner (dineshannayya), interim, 2026-11-28 |

## Further Security Owner inputs (questions, no proposed answer)

| ID | Input to request | Why it matters |
|---|---|---|
| S09 | Credential expiry and clock-skew handling | Avoid inconsistent expiry decisions between client and service. |
| S10 | Replay protection and request freshness | Prevent unintended replay of state-changing requests. |
| S11 | Correlation ID generation and trust | A client-supplied ID must not become trusted security evidence. |
| S12 | Credential rotation and revocation behaviour | Define how quickly invalidated credentials stop working. |
| S13 | Authentication failure response consistency, reviewed together with the decision that `JOB_NOT_FOUND` may stand in for `PERMISSION_DENIED` | Avoid disclosing whether a principal or resource exists. |
| S14 | Sensitive metadata retention and access | Define logging, tracing and retention boundaries. |
| S15 | TLS certificate validation and trust requirements | A TLS version alone does not define secure transport. |

## Status of S09 to S15

Not answered on 2026-11-28; they stay open and block approval until answered or explicitly deferred by the Security Owner.

## Review in three groups

- API owner: O1, O2, O3 and O5 (resource contract, idempotency and compatibility).
- Security Owner: O4, O6, O7, O8 and S09 to S15.
- Programme: which confirmed inputs close the remaining gaps and what evidence is needed before a contract can be tagged as approved. Criterion F (a real implementation runs the suite), the approvals, the kritva-program decision and the release tag remain separate steps.

Confirming inputs would be followed by updating the draft contract, fixtures and G0-02 in a separate change. The record is owner-held interim approval, not independent review.
