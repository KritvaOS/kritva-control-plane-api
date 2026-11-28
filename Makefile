# kritva-control-plane-api: make targets (Kritva Makefile standard). `make` or `make help` lists the targets.
.DEFAULT_GOAL := help
.PHONY: help check docs-check check-readme readme-test commit-test fixtures-check mock-conformance preflight preflight-commits

help: ## Show this list
	@awk 'BEGIN { FS = ":.*##"; printf "\nUsage: make <target> [VAR=value ...]\n\n" } /^[a-zA-Z0-9_.-]+:[^=].*##/ { printf "  %-20s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

REQUIRED := conformance/manifest.json conformance/lifecycle.json AGENTS.md CONTRIBUTING.md GOVERNANCE.md REQUIREMENTS.md VERSIONING.md SECURITY.md LICENSE README.md CHANGELOG.md .github/CODEOWNERS

check: ## Required files exist
	@for f in $(REQUIRED); do test -f $$f || { echo "missing $$f"; exit 1; }; done
	@echo "check ok"
docs-check: ## Every relative Markdown link points to an existing file
	@python3 scripts/docs_check.py
check-readme: ## Structural check of README.md (metadata, topics, relative links)
	@python3 scripts/check_readme.py README.md
readme-test: ## README checker unit tests (same as the readme-check workflow)
	@python3 -m unittest discover -s tests/readme_check -v
commit-test: ## Commit-message checker unit tests (same as the commit-message-check workflow)
	@python3 -m unittest discover -s tests/commit_message_check -v
fixtures-check: ## Validate the DRAFT fixtures and lifecycle offline and run the validator tests
	@python3 -m unittest discover -s tests/conformance
	@python3 scripts/validate_fixtures.py
mock-conformance: ## Run the semantic conformance runner against the labelled MOCK (DRAFT; exit 4 if incomplete)
	@python3 conformance/runner.py
preflight-commits: ## Check commit messages since PREFLIGHT_BASE (default origin/main)
	@python3 scripts/security/check_commit_messages.py --range "$(or $(PREFLIGHT_BASE),origin/main)..HEAD"
preflight: check docs-check check-readme readme-test commit-test fixtures-check mock-conformance preflight-commits ## Run the CI checks locally (secret-scan runs in CI only)
