# Conformance (DRAFT)

Status: DRAFT proposal, not approved. These fixtures check the draft schemas in [../schemas](../schemas) and the draft lifecycle in [../docs/contract-draft.md](../docs/contract-draft.md). They are not evidence that any service conforms, and a pass is not approval of a contract version.

- `fixtures/valid/` must pass its schema; `fixtures/invalid/` must fail it. `manifest.json` names each fixture's schema and expectation; a fixture not listed there is an error.
- `lifecycle.json` lists the draft transitions and accepted or rejected state sequences. This is a static semantic check of the draft, not a test of a service.
- Run `make fixtures-check`. It uses only the Python standard library and a small validator for the schema keywords the draft uses; it is not a general JSON Schema validator.
- Not here yet: a labelled MOCK service and a runner that exercises operations (a later pull request).
