# Capability Statement (G0-01)

Status: PROPOSAL ONLY, NOT A CONFIRMED GATE 0 INPUT.

The answers and dispositions below are advisory proposals prepared by an AI agent from identified public KRITVA sources at the project owner's request. They are not approved API requirements, confirmed capabilities, or evidence that Gate 0 is satisfied. PROPOSED: REQUIRED, PROPOSED: DEFERRED and PROPOSED: NOT REQUIRED are proposed dispositions only and do not indicate owner approval. NOT PROVIDED means the public evidence does not establish an answer; it must not be read as the absence of a requirement. An item may be marked PROVIDED only after the accountable owner supplies or explicitly confirms its answer and the public-safe content is reviewed. An item may be marked APPROVED only through the applicable approval process. A document containing proposed answers does not satisfy G0-01; approval of the eventual API contract is a separate step.

Who answers: the project owner (GitHub `dineshannayya`) confirms the answers on behalf of the RaaS API owner role. This is an interim assignment (see GOVERNANCE.md); a later change of holder is an incremental update.

Rules for every confirmed answer: state only externally observable requirements. Do not give internal service names, resource or data models, production limits, policy rules, role names or credentials. Nothing is pasted from a private repository. Every confirmed answer is a statement the answerer confirmed.

## Disposition values

Each item gets one: REQUIRED, NOT REQUIRED, DEFERRED, or NOT PROVIDED. NOT REQUIRED and DEFERRED are deliberate answers; NOT PROVIDED means nobody has answered. A question being listed here does not make its subject part of the contract.

## Public references (not proposed answers)

- Kritva SDK task KOS-SDK-004 scope: a typed client for approved Control Plane APIs. Its stated out-of-scope items are server, billing and booking, authorization policy and credential issuance. Whether these are outside every possible contract is for the API owner to confirm (Q10).
- kritva-program D-156 (implementation stays private) and D-162 (this repository holds the contract and conformance suite only).

## Questions

| ID | Question | Proposed answer | Proposed disposition | Public source basis | Confirmation status | Confirmed answer | Confirmed by, role, date | Publication review |
|---|---|---|---|---|---|---|---|---|
| Q01 | What are the user-visible capability areas the contract must express? Name them by user need. This is a prompt, not a target count. | Proposed areas, each its own proposal: (a) resource model and versioning; (b) job and run lifecycle (submit, status, cancel, result retrieval); (c) observable authorization behaviour (private policy, roles and implementation stay out). Source: public programme planning rows. Conformance is an artefact of the repository, not a user-facing capability. | PROPOSED: REQUIRED for (a), (b) and (c) separately | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q02 | Which actors use each area: SDK clients, human operators, community implementations, other authorized consumers? | SDK clients (KOS-SDK-004) and any conforming implementation. Human operators and other consumers: not supported by public sources. | PROPOSED: SDK client REQUIRED; others NOT PROVIDED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q03 | Which operations are read-only, and which create, update or delete state? Not every kind need apply. | Job and run lifecycle implies state-changing submit and cancel and read-only status and result retrieval. Create/update/delete of other resources: not supported by public sources. | PROPOSED: REQUIRED for submit, cancel, status, result; others NOT PROVIDED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q04 | Which operations are long-running and need status reporting or cancellation? | Job and run execution is long-running by nature, so submit needs a status query and cancellation. Cancellation semantics are defined in the contract (GOVERNANCE.md criterion E). | PROPOSED: REQUIRED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q05 | Which state-changing operations need idempotency, and what key lifetime is expected? | Submit (and any other state-changing operation a client may retry) needs idempotency; key scope and lifetime to be defined in the draft. The SDK must not automatically retry a non-idempotent operation. | PROPOSED: REQUIRED for submit; key lifetime NOT PROVIDED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q06 | If collections are exposed: what pagination model and consistency expectations apply? | Only if job or run collections are listed. No public source says they are. | PROPOSED: DEFERRED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q07 | Are rate limits visible in the contract? If so, how do clients discover throttling and retry guidance? | No public source. Keep out of v0.1 unless the owner requires it; if an implementation throttles, the error contract can carry a retryable class. | PROPOSED: DEFERRED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q08 | Is tenant or organization context required? State the requirement only; do not prescribe a tenancy model. | No public source. Do not prescribe a tenancy model; ask whether any context identifier is required before the draft. | PROPOSED: NOT PROVIDED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q09 | Does asynchronous completion or state change need an event interface? Leave the mechanism undecided. | Events are not established by public sources. Proposed initial approach, pending confirmation: clients poll the status operation. | PROPOSED: DEFERRED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q10 | What is explicitly outside the public contract? Confirm or correct the public references above. | Proposed exclusions, each needing explicit owner confirmation: the private implementation; billing and booking; the authorization policy engine; credential issuance and secret management; private data and deployment schemas; RaaS internal services. SDK-004 scope excludes several of these, which does not by itself exclude them from the whole contract. | PROPOSED: provisional; each exclusion UNCONFIRMED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |
| Q11 | Which error categories must be stable, which are retryable, and are correlation identifiers needed? | Two proposals. (1) Stable machine-readable error categories with a retryable or non-retryable classification and no sensitive fields in errors (SDK AC-005). (2) A correlation identifier in errors. | (1) PROPOSED: REQUIRED. (2) PROPOSED: REQUIRED only if the owner confirms, otherwise NOT PROVIDED | Public programme plan and SDK acceptance criteria | UNCONFIRMED | | | PENDING |

## Gate effect

G0-01 becomes Provided only when the answerer has confirmed the answers and the project owner has completed the publication review. Provided does not mean approved: approving a contract version is a separate decision under GOVERNANCE.md.
