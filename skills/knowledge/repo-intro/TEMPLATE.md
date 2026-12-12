---
name: my-service-intro
description: |
  System doc for my-service. Architecture, key files, make targets,
  and contributing guidelines.
---

# my-service

## Overview

_One paragraph: what this service does and who uses it._

## Architecture

_Key components, data flow, external dependencies._

## Key files

| Path | Purpose |
|------|---------|
| `cmd/main.go` | _Entry point_ |
| `pkg/api/` | _API handlers_ |
| `internal/` | _Business logic_ |

## Make targets

| Target | Purpose |
|--------|---------|
| `make build` | Build the binary |
| `make test` | Run unit tests |
| `make lint` | Run linters |
| `make validate-all` | Run all checks (lint + test + format) |
| `make run` | Start locally |

## Contributing and validation

Before opening a PR:

```bash
make validate-all
```

This runs linting, formatting checks, and tests.

## API

_Key endpoints, request/response formats, auth requirements._

## Configuration

_Environment variables, config files, feature flags._
