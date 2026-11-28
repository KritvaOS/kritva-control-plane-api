# Conformance (DRAFT)

Status: DRAFT proposal, not approved. These fixtures check the draft schemas in [../schemas](../schemas) and the draft lifecycle in [../docs/contract-draft.md](../docs/contract-draft.md). They are not evidence that any service conforms, and a pass is not approval of a contract version.

- `fixtures/valid/` must pass its schema; `fixtures/invalid/` must fail it. `manifest.json` names each fixture's schema and expectation; a fixture not listed there is an error.
- `lifecycle.json` lists the draft transitions and accepted or rejected state sequences. This is a static semantic check of the draft, not a test of a service.
- Run `make fixtures-check`. It uses only the Python standard library and a small validator for the schema keywords the draft uses; it is not a general JSON Schema validator.
- `mock_service.py` is a labelled MOCK of the draft (in-memory, fake placeholder credentials, every response carries `X-Kritva-Mock: true`). It is not an implementation or a reference and has a mock-only control endpoint that is not part of the contract.
- `runner.py` exercises the draft semantics: idempotency, the three auth error classes, errors validated against the error schema, the lifecycle through the operations, result and cancel. `make mock-conformance` runs it against the MOCK. Against another service (`--base-url`) the checks that need mock controls are skipped and the run exits 4 (incomplete), never 0. A pass is about the draft semantics, not approval.
