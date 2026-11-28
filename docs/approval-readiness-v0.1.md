# Approval Readiness, v0.1 Draft

Status: ASSESSMENT ONLY, NOT AN APPROVAL (owner decisions recorded at the end). This records how the v0.1 DRAFT in [contract-draft.md](contract-draft.md) measures against the approval criteria A to F and the approval sequence in [GOVERNANCE.md](../GOVERNANCE.md). It was prepared by an AI agent (advisory) for the project owner. It approves nothing.

## Criteria A to F

| Criterion | Evidence in the draft | Gap |
|---|---|---|
| A. Identity and versioning | Contract version string; versioned path `/v0.1`; 0.x gives no compatibility promise (contract-draft.md section 2, VERSIONING.md) | No deprecation or breaking-change policy for 0.x beyond "none promised". No discovery endpoint by decision D5. |
| B. Resource and operation model | Job resource and four operations; schemas; state machine (sections 3 to 5) | The job specification schema owner and the `type` and `schema_version` values are not defined. |
| C. Error contract | Error object, categories, proposed code list, retryable flag, correlation id, safe messages (section 6); error schema and fixtures | The code list beyond the three confirmed auth distinctions is a proposal that the owner accepted only as a draft. |
| D. Authentication and authorization boundary | Confirmed requirements restated (section 9); the three distinct error classes | Authentication mechanism classes, token audience and scope, per-request credential supply and expiry handling, TLS minimum and the sensitive-field list are NOT PROVIDED. The Security Owner review has not happened. |
| E. Operation semantics | Idempotency replay and conflict; cancel is a request; timeout does not prove rollback; the cancel race (sections 4, 7, 8) | Idempotency key scope, lifetime and replay after expiry are not provided. |
| F. Conformance evidence | Schemas; valid and invalid fixtures; lifecycle check; labelled MOCK and runner (conformance/) | Evidence is against the draft and the MOCK only. No real implementation has run the suite, so there is no implementation evidence. |

## Approval sequence

| Step | State |
|---|---|
| 1. Repository exists and CI passes | Done (readme-check, commit-message-check, secret-scan, fixtures-check, mock-conformance) |
| 2. Draft proposal opened as a pull request | Done (v0.1 DRAFT merged; draft decisions D1 to D7 accepted) |
| 3. Private feasibility review by the implementation team | Not done. Owner-held for now; its outcome is recorded here without private detail |
| 4. Security Owner review of the authentication and authorization boundary | Not done. Owner-held, not independent; blocked by the NOT PROVIDED items in D |
| 5. API owner approves a version | Not done |
| 6. kritva-program decision records the approval | Not done |
| 7. Public release tag | Not done |
| 8. Consumers pin the tag | Not done; KOS-SDK-004 stays NOT_STARTED |

## What this means

The draft is a sound 0.x proposal, but criteria B, D, E and F each have a stated gap. Approving v0.1 as complete would overstate it. Two honest paths exist:

- Close the gaps first: name the job specification owner, set idempotency key rules, and obtain the Security Owner's mechanics, then approve a v0.1 that satisfies A to F.
- Approve an early 0.1.0 explicitly as an incomplete proposal, listing each gap as a known limitation, so the SDK can begin work that does not depend on the missing pieces. This needs the owner's explicit decision and a kritva-program decision, and it must not be described as meeting A to F.

## Update (2026-11-28, inputs O1 to O8)

The owner accepted proposals O1 to O8 as draft inputs (see [open-inputs-v0.1.md](open-inputs-v0.1.md)). This narrows gaps A, B, D and E but does not close them: the `type` syntax and `schema_version` format, the idempotency retention period and request-equality rule, and the Security Owner questions S09 to S15 remain open. Criterion F (a real implementation runs the suite) and approval steps 3 to 8 are unchanged. Nothing is approved.

## Update (2026-11-28, round 2 inputs)

The owner also accepted R1 to R3 and S09 to S15 as draft inputs (owner-held, not independent). The `type` syntax, `schema_version` format, idempotency retention floor and equivalence rule, and the security requirements S09 to S15 are now in the draft, schemas, fixtures and mock. What remains open for approval: the implementation values still NOT PROVIDED (actual retention period, revocation propagation maximum, clock-skew tolerance, log retention), principal identity under credential rotation, criterion F (the private implementation runs the conformance suite), the Security Owner review of the boundary, API owner approval, the kritva-program decision and the release tag. Nothing is approved.

## Owner decisions (2026-11-28, kritva-program D-163)

The owner chose to close the gaps before approving a version. A draft tag does not satisfy the Kritva SDK's requirement for an approved contract. Preparatory SDK work that does not depend on an approved contract may proceed without starting KOS-SDK-004. A real implementation must run the conformance suite before approval. Still open: the job specification schema owner, idempotency key scope and lifetime, a 0.x deprecation policy, and the Security Owner mechanics.
