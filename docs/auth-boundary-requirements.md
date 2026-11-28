# Authentication and Authorization Boundary Requirements (G0-02)

Status: G0-02 IS PROVIDED (answers confirmed and publication review done by the project owner, dineshannayya, interim, 2026-11-28). Provided is not Approved; approval of a contract version is a separate step under GOVERNANCE.md.

The project owner (dineshannayya) confirmed every proposed answer as written, each in the Confirmed answer column. Items with no public basis stay NOT PROVIDED. The owner's publication-safety review (nothing discloses the private implementation) is recorded as done in the last column. The text below first states the original proposal basis.

Original proposal notice:

The answers and dispositions below are advisory proposals prepared by an AI agent from identified public KRITVA sources at the project owner's request. They are not approved API requirements, confirmed capabilities, or evidence that Gate 0 is satisfied. PROPOSED: REQUIRED, PROPOSED: DEFERRED and PROPOSED: NOT REQUIRED are proposed dispositions only and do not indicate owner approval. NOT PROVIDED means the public evidence does not establish an answer; it must not be read as the absence of a requirement. An item may be marked PROVIDED only after the accountable owner supplies or explicitly confirms its answer and the public-safe content is reviewed. An item may be marked APPROVED only through the applicable approval process. A document containing proposed answers does not satisfy G0-02; approval of the eventual API contract is a separate step.

Who answers: the Security Owner. The central program role is SECURITY_OWNER (kritva-program D-032; the holder is recorded in kritva-program, not here). Review by this role is owner-held under the interim governance of D-047 and is not independent review. The project owner (GitHub `dineshannayya`) holds the role for now. The author of a document or contract draft (including an AI agent) does not approve the security boundary.

Rules for every confirmed answer: state externally observable requirements only. Do not give actual policy rules, internal role names, production limits or credentials. Nothing is pasted from a private repository.

## Disposition values

REQUIRED, NOT REQUIRED, DEFERRED, or NOT PROVIDED, as in capability-statement.md.

## Public references (not proposed answers)

- Kritva SDK acceptance criteria AC-002 (credentials injected, never logged), AC-003 (client checks do not replace server authorization) and AC-005 (errors do not leak sensitive data).
- GOVERNANCE.md criterion D: the contract states what credentials a client presents and what the service decides.

## Questions

| ID | Question | Proposed answer | Proposed disposition | Public source basis | Confirmation status | Confirmed answer | Confirmed by, role, date | Publication review |
|---|---|---|---|---|---|---|---|---|
| S01 | Which classes of authentication mechanism must clients be able to use? State requirements, not products. | Requirements only: the contract must let a client present a credential supplied by an injected provider; it names no product. Mechanism classes are the Security Owner's to state. | PROPOSED: REQUIRED (credential-provider interface); mechanism classes NOT PROVIDED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED (credential-provider interface); mechanism classes NOT PROVIDED | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S02 | What token audience and scope requirements apply? | The contract states that a credential is bound to the service and scoped to what it permits. Concrete audience and scope rules are the Security Owner's to state. | PROPOSED: NOT PROVIDED | Public programme plan and SDK acceptance criteria | NOT PROVIDED | NOT PROVIDED | Project owner (dineshannayya), interim, 2026-11-28 (confirmed as unanswered) | DONE (owner, 2026-11-28) |
| S03 | What must clients do about credential injection, refresh, rotation and expiry? | Supported by SDK scope: credentials come from an injected provider and credential issuance is outside the contract. Unconfirmed mechanics, to be confirmed by the Security Owner: whether a credential is supplied on each request, and how expiry is handled (a defined error class and refresh through the provider). | PROPOSED: REQUIRED for injection and no issuance; per-request supply and expiry handling NOT PROVIDED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED for injection and no issuance; per-request supply and expiry handling NOT PROVIDED. | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S04 | What does the contract say about authorization? Confirm the statement that the service decides and client checks are advisory only. | The service decides authorization. Client-side checks are advisory and never replace service authorization (SDK AC-003). The contract specifies no policy. | PROPOSED: REQUIRED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S05 | What behaviour is required on invalid or expired credentials and on authorization denial, including error classes that do not leak sensitive data? | Proposed: stable error classes for unauthenticated, authorization denied and, if the owner confirms it is distinguishable, expired credential. Errors carry no credential material (SDK AC-005). The taxonomy is a contract design choice for the owner to confirm. | PROPOSED: REQUIRED; taxonomy UNCONFIRMED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED; taxonomy as proposed, with expired credential distinguishable. | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S06 | Which fields and headers must clients and implementations redact from logs? | Authorization headers, tokens and sensitive request or response payload fields are never logged or echoed (SDK AC-002). The contract lists the fields; the Security Owner confirms the list. | PROPOSED: REQUIRED; field list NOT PROVIDED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED; field list NOT PROVIDED | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S07 | What are the transport security minimums, including TLS? | Proposed baseline: transport is encrypted. This is a security baseline, not stated by the cited public sources. Minimum TLS version is for the Security Owner. | PROPOSED: REQUIRED; minimum NOT PROVIDED | Public programme plan and SDK acceptance criteria | CONFIRMED | REQUIRED; minimum NOT PROVIDED | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |
| S08 | Which security-relevant events must the contract let an implementation emit? Do not prescribe storage. | Operations that change state or deny access should let an implementation emit an audit event carrying a correlation identifier. No storage or format is prescribed. | PROPOSED: DEFERRED to the Security Owner | Public programme plan and SDK acceptance criteria | CONFIRMED | DEFERRED to the Security Owner | Project owner (dineshannayya), interim, 2026-11-28 | DONE (owner, 2026-11-28) |

## Gate effect

G0-02 became Provided only when the Security Owner has confirmed the answers and the project owner has completed the publication review. Provided is separate from Approved.
