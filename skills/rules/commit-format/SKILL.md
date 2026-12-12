---
name: commit-format
description: |
  Enforces commit message format when writing commits. Use whenever creating
  a git commit in any team repo. Triggered by: 'commit format', 'commit
  convention', 'how should I format my commit'.
---

# Commit Format

> `/setup` records each repo's detected commit format here, learned from its
> git history. A recorded repo format overrides the default below. When
> nothing is recorded, `/implement-ticket` discovers the format per repo on
> the fly; this default is only the last fallback.

All commits follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

## Format

```
[JIRA-TICKET |] type: message

[optional body]

[optional footer(s)]
Signed-off-by: Name <email>
```

## Jira ticket requirements

- **`feat` and `fix` commits must include a Jira ticket** (in subject or body).
- **Other types do not require a Jira ticket.**

Jira ticket in subject (recommended for feat/fix):
```
PROJ-1234 | feat: add IPv6 support
```

Jira ticket in body (alternative):
```
feat: add IPv6 support

Fixes: PROJ-1234
```

## Allowed types

| Type | Description | Jira required? |
|------|-------------|----------------|
| `feat` | New feature | Yes |
| `fix` | Bug fix | Yes |
| `build` | Build system or dependencies | No |
| `chore` | Maintenance | No |
| `ci` | CI configuration | No |
| `docs` | Documentation | No |
| `perf` | Performance | No |
| `refactor` | Restructuring | No |
| `style` | Formatting | No |
| `test` | Tests | No |

## DCO sign-off (required)

All commits must include DCO sign-off. Use `git commit -s`.

```
Signed-off-by: Your Name <your-email@example.com>
```

## AI co-authorship

When AI assisted, add before the sign-off line:

```
Co-Authored-By: Claude <noreply@anthropic.com>
```

## PR title

Same format as commit subject:
```
PROJ-1234 | feat: add login flow
```

`feat` and `fix` PRs must include a Jira ticket (in title or description).

## Example

```
PROJ-1234 | feat: add network configuration options

Adds IPv6 settings to the network configuration.
Existing IPv4 logic remains unchanged.

Co-Authored-By: Claude <noreply@anthropic.com>
Signed-off-by: Your Name <your-email@example.com>
```
