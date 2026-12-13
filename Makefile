# Team Workspace Makefile
# Utilities for managing cloned repositories

-include .env

WORK_DIRECTORY ?= work
UPSTREAM_REMOTE ?= $(UPSTREAM_REMOTE_LOCAL_NAME)
FORK_REMOTE ?= $(FORK_REMOTE_LOCAL_NAME)

.PHONY: clone-repos help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

clone-repos: ## Clone all repositories from workspace.yaml
	@mkdir -p $(WORK_DIRECTORY)
	@echo "Cloning repositories to $(WORK_DIRECTORY)/..."
	@python3 scripts/clone-repos.py
