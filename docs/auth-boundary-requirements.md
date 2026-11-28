# Authentication and Authorization Boundary Requirements (G0-02)

Status: NOT PROVIDED. This template is blank on purpose. It holds questions and public references only. No answer is proposed.

Who answers: the Security Owner. The central program role is SECURITY_OWNER (kritva-program D-032; the holder is recorded in kritva-program, not here). Review by this role is owner-held under the interim governance of D-047 and is not independent review. The author of a document or contract draft does not approve the security boundary.

Rules for every answer: state externally observable requirements only. Do not give actual policy rules, internal role names, production limits or credentials. Nothing is pasted from a private repository.

## Disposition values

REQUIRED, NOT REQUIRED, DEFERRED, or NOT PROVIDED, as in capability-statement.md.

## Public references (not proposed answers)

- Kritva SDK acceptance criteria AC-002 (credentials injected, never logged), AC-003 (client checks do not replace server authorization) and AC-005 (errors do not leak sensitive data).
- GOVERNANCE.md criterion D: the contract states what credentials a client presents and what the service decides.

## Questions

| ID | Question | Answer | Disposition | Answered by | Confirmation date | Source | Publication review |
|---|---|---|---|---|---|---|---|
| S01 | Which classes of authentication mechanism must clients be able to use? State requirements, not products. | | NOT PROVIDED | | | | |
| S02 | What token audience and scope requirements apply? | | NOT PROVIDED | | | | |
| S03 | What must clients do about credential injection, refresh, rotation and expiry? | | NOT PROVIDED | | | | |
| S04 | What does the contract say about authorization? Confirm the statement that the service decides and client checks are advisory only. | | NOT PROVIDED | | | | |
| S05 | What behaviour is required on invalid or expired credentials and on authorization denial, including error classes that do not leak sensitive data? | | NOT PROVIDED | | | | |
| S06 | Which fields and headers must clients and implementations redact from logs? | | NOT PROVIDED | | | | |
| S07 | What are the transport security minimums, including TLS? | | NOT PROVIDED | | | | |
| S08 | Which security-relevant events must the contract let an implementation emit? Do not prescribe storage. | | NOT PROVIDED | | | | |

## Gate effect

G0-02 becomes Provided only when the Security Owner has confirmed the answers and the project owner has completed the publication review. Provided is separate from Approved.
