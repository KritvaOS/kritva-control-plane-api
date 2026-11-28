# Versioning

Contract versions use `MAJOR.MINOR.PATCH`. Versions below 1.0.0 are proposals or early releases: any change may break compatibility and no compatibility is promised.

A version is released only as a git tag `vMAJOR.MINOR.PATCH` created after the approval sequence in GOVERNANCE.md completes. Consumers pin a tag and its commit SHA. Branch heads are never a released contract.

From 1.0.0: a breaking change to the contract or its error codes needs a new MAJOR version; a backward compatible addition needs a new MINOR; a clarification or fix that changes no behaviour needs a PATCH. Each release is described in CHANGELOG.md.

No version has been released.
