PYTHON ?= python3
MARKDOWNLINT ?= npx --yes markdownlint-cli2@0.24.2
ZENSICAL ?= zensical

.DEFAULT_GOAL := help

.PHONY: help fmt lint test build docs serve clean

help: ## List the available targets
	@grep -hE '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  %-8s %s\n", $$1, $$2}'

fmt: ## Regenerate the rule pages from rules/*.yaml
	$(PYTHON) scripts/gen_docs.py

lint: ## Validate rules, profiles and the manifest, and lint YAML and Markdown
	$(PYTHON) scripts/validate.py
	$(PYTHON) -m yamllint -c configs/yamllint.yaml .
	$(MARKDOWNLINT) --config configs/markdownlint.yaml "**/*.md" "#site"

test: ## Check that the generated rule pages are up to date
	$(PYTHON) scripts/gen_docs.py --check

build: docs ## Build the documentation site (same as docs)

docs: ## Build the documentation site into site/, with the JSON schemas
	$(ZENSICAL) build --clean --strict
	mkdir -p site/schemas
	cp schemas/*.json site/schemas/

serve: ## Serve the documentation site locally with live reload
	$(ZENSICAL) serve

clean: ## Remove the built site
	rm -rf site
