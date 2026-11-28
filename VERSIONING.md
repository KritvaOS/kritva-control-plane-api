# Versioning

Contract versions use `MAJOR.MINOR.PATCH`. Versions below 1.0.0 are proposals or early releases: any change may break compatibility and no compatibility is promised.

A version is released only as a git tag `vMAJOR.MINOR.PATCH` created after the approval sequence in GOVERNANCE.md completes. Consumers pin a tag and its commit SHA. Branch heads are never a released contract.

In 0.x, breaking changes are permitted. Each increments the MINOR version and is listed under a Breaking heading in CHANGELOG.md (accepted input O3, 2026-11-28).

From 1.0.0: a breaking change to the contract or its error codes needs a new MAJOR version; a backward compatible addition needs a new MINOR; a clarification or fix that changes no behaviour needs a PATCH. Each release is described in CHANGELOG.md.

Pre-release tags are named `vMAJOR.MINOR.PATCH-draft.N`. A draft tag is a published proposal. Its release description states that it is an incomplete proposal, not approved for SDK integration, and it never satisfies a consumer's requirement for an approved contract.

Deprecation guarantees from 1.0.0 (for example one MINOR release or 90 days before removal) are a candidate and are not committed until the owner approves a specific policy.

No version has been released.
