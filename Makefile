UV ?= uv

.PHONY: help install lock lint format mypy verify

help: ## Show available targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install the package and development dependencies
	$(UV) sync --locked --extra dev

lock: ## Refresh uv.lock from pyproject.toml
	$(UV) lock

lint: ## Run Ruff lint checks
	$(UV) run --locked --extra dev ruff check .

format: ## Auto-format and apply safe Ruff fixes
	$(UV) run --locked --extra dev ruff format .
	$(UV) run --locked --extra dev ruff check . --fix

mypy: ## Type-check the package
	$(UV) run --locked --extra dev mypy -p ola_evals

verify: ## Check formatting, lint, and types without editing source files
	$(UV) run --locked --extra dev ruff format . --check
	$(MAKE) lint mypy
