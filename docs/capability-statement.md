# Capability Statement (G0-01)

Status: NOT PROVIDED. This template is blank on purpose. It holds questions and public references only. No answer is proposed, and none may be inferred from public documents or from private material.

Who answers: the RaaS API owner (to be named by the project owner). The project owner relays the answers.

Rules for every answer: state only externally observable requirements. Do not give internal service names, resource or data models, production limits, policy rules, role names or credentials. Nothing is pasted from a private repository. Every answer is a statement the answerer confirmed.

## Disposition values

Each item gets one: REQUIRED, NOT REQUIRED, DEFERRED, or NOT PROVIDED. NOT REQUIRED and DEFERRED are deliberate answers; NOT PROVIDED means nobody has answered. A question being listed here does not make its subject part of the contract.

## Public references (not proposed answers)

- Kritva SDK task KOS-SDK-004 scope: a typed client for approved Control Plane APIs. Its stated out-of-scope items are server, billing and booking, authorization policy and credential issuance. Whether these are outside every possible contract is for the API owner to confirm (Q10).
- kritva-program D-156 (implementation stays private) and D-162 (this repository holds the contract and conformance suite only).

## Questions

| ID | Question | Answer | Disposition | Answered by | Confirmation date | Source | Publication review |
|---|---|---|---|---|---|---|---|
| Q01 | What are the user-visible capability areas the contract must express? Name them by user need. This is a prompt, not a target count. | | NOT PROVIDED | | | | |
| Q02 | Which actors use each area: SDK clients, human operators, community implementations, other authorized consumers? | | NOT PROVIDED | | | | |
| Q03 | Which operations are read-only, and which create, update or delete state? Not every kind need apply. | | NOT PROVIDED | | | | |
| Q04 | Which operations are long-running and need status reporting or cancellation? | | NOT PROVIDED | | | | |
| Q05 | Which state-changing operations need idempotency, and what key lifetime is expected? | | NOT PROVIDED | | | | |
| Q06 | If collections are exposed: what pagination model and consistency expectations apply? | | NOT PROVIDED | | | | |
| Q07 | Are rate limits visible in the contract? If so, how do clients discover throttling and retry guidance? | | NOT PROVIDED | | | | |
| Q08 | Is tenant or organization context required? State the requirement only; do not prescribe a tenancy model. | | NOT PROVIDED | | | | |
| Q09 | Does asynchronous completion or state change need an event interface? Leave the mechanism undecided. | | NOT PROVIDED | | | | |
| Q10 | What is explicitly outside the public contract? Confirm or correct the public references above. | | NOT PROVIDED | | | | |
| Q11 | Which error categories must be stable, which are retryable, and are correlation identifiers needed? | | NOT PROVIDED | | | | |

## Gate effect

G0-01 becomes Provided only when the answerer has confirmed the answers and the project owner has completed the publication review. Provided does not mean approved: approving a contract version is a separate decision under GOVERNANCE.md.
