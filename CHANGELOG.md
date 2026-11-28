# Changelog

## Unreleased
- Add round 2 UNCONFIRMED proposals R1 to R3 and S09 to S15 to docs/open-inputs-v0.1.md (idempotency retention and equality, type and version syntax, clock skew, replay, correlation ID, revocation, response consistency, logging, TLS validation). Proposals only; nothing is decided or approved.
- Record the owner's acceptance of open inputs O1 to O8 (2026-11-28): UNSUPPORTED_SPEC_TYPE, idempotency scope and expiry, 0.x breaking-change policy, bearer credential, credential supply and retry-once on expiry, TLS 1.2 minimum, sensitive data classes. G0-02 rows updated. S09 to S15 and several details stay open; nothing is approved.
- Add docs/open-inputs-v0.1.md: UNCONFIRMED proposed answers O1 to O8 for the open approval inputs (job spec ownership, idempotency key rules, 0.x deprecation policy, authentication mechanics). Proposals only; nothing is decided or approved.
- Record the release strategy (kritva-program D-163): gaps are closed before approval, draft tags are `-draft.N` and never satisfy Gate 0, and approval requires a run of the conformance suite by the private implementation, not the MOCK alone.
- Add docs/approval-readiness-v0.1.md: an assessment of the v0.1 DRAFT against approval criteria A to F and the approval sequence. Assessment only; nothing is approved.
- Record the owner's acceptance of draft decisions D1 to D7 (2026-11-28): Job only, typed-but-opaque envelope, lifecycle with the cancellation race (CANCEL_REQUESTED may go to SUCCEEDED or FAILED), idempotency semantics, versioned path binding, inline result, JOB_NOT_FOUND may stand in for PERMISSION_DENIED. Lifecycle check, fixtures, mock and runner updated. Still a DRAFT, not approved.
- Add a labelled MOCK service and a semantic conformance runner for the DRAFT (`make mock-conformance`, mock-conformance workflow). The mock is not an implementation; a run against another service is incomplete (exit 4). No approval.
- Add DRAFT conformance fixtures (valid and invalid), a draft lifecycle check, an offline stdlib validator (`make fixtures-check`) and the fixtures-check workflow. Schema validation only; no mock service, no approval.
- Add the v0.1 DRAFT contract proposal: docs/contract-draft.md (authoritative semantics), api/v0.1/openapi.yaml (proposed HTTP binding) and schemas/. Job resource only, four operations. Not approved, no stability guarantee; open items are listed in the document.
- Record the owner's publication review (2026-11-28): G0-01 and G0-02 are Provided. Neither is approval of a contract version.
- Record the owner's confirmation (2026-11-28) of the proposed G0-01 and G0-02 answers as written; unanswered items stay NOT PROVIDED. Publication review is pending, so neither input is Provided yet.
- Add response templates for G0-01 (docs/capability-statement.md) and G0-02 (docs/auth-boundary-requirements.md) carrying UNCONFIRMED proposed answers from public sources only; name the Security Owner role and the interim owner assignment in GOVERNANCE.md. Neither input is Provided. No API design.
- Add REQUIREMENTS.md: Gate 0 readiness checklist and client requirements. No API design.
- Bootstrap the repository: governance documents, README, code owners and the readme-check, commit-message-check and secret-scan workflows. No contract, no conformance suite and no release is included.
