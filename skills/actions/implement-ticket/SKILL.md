---
name: implement-ticket
description: |
  End-to-end Jira ticket implementation workflow. Reads a Jira ticket, plans
  the implementation, writes code and tests, validates, commits with
  Conventional Commits + DCO, pushes to a fork, and opens a draft PR.
  Triggered by: 'implement-ticket', 'implement ticket', 'fix ticket',
  'work on ticket', or any message indicating intent to implement a Jira issue.
user_invocable: true
---

# Implement Ticket

End-to-end implementation workflow: understand ticket, plan, implement, test, validate, commit, open PR.

---

## Step 1: Get ticket ID

If the user provided a ticket ID (e.g., `PROJ-1234` or just `1234`), use it.

Otherwise, ask:
```
Which Jira ticket should I work on? (e.g., PROJ-1234 or just 1234)
```

Normalize the input:
- If just numbers, read the Jira project key from `workspace.yaml` (`workspace.jira_project`) and prefix it.
- Accept full URL format: extract the ticket ID.

---

## Step 2: Read ticket

Try these methods in order:

### Method A: Atlassian CLI (preferred)

```bash
acli jira workitem view PROJ-1234
acli jira workitem comment list --key PROJ-1234
```

Always read comments for clarifications and context.

### Method B: Jira MCP

Use `mcp__atlassian__getJiraIssue` with the ticket key.

### Method C: REST API

```bash
source .env 2>/dev/null
curl -s -u "$ATLASSIAN_EMAIL:$ATLASSIAN_API_TOKEN" \
  "https://${ATLASSIAN_SITE}/rest/api/3/issue/PROJ-1234"
```

---

## Step 3: Display and confirm

Show the user what you found:

```
Ticket: PROJ-1234
Summary: {summary}
Type: {type} | Priority: {priority}
Status: {status}
Description: {description}
```

Ask: `Ready to proceed?`

Once confirmed, transition to "In Progress":

```bash
acli jira workitem transition PROJ-1234 "In Progress"
```

---

## Step 4: Locate repository

1. Read `WORK_DIRECTORY` from `.env` (default: `work`).
2. Match the ticket to a repo using its components, description, or the systems table in `CLAUDE.md`.
3. If a system doc exists (`skills/knowledge/repo-intro/{repo}/SKILL.md`), read it for architecture context.
4. Navigate to the repo. If not cloned, run `make clone-repos`.

---

## Step 5: Plan

Use `EnterPlanMode`:

1. Read relevant files (2-5 files typically).
2. Design the solution: what files change, what gets added/modified.
3. Consider testing: existing tests, new tests needed.
4. Write a step-by-step plan with file paths and verification steps.

Use `ExitPlanMode` to present. Wait for user approval.

---

## Step 6: Implement

Work through the approved plan:
- Follow existing code patterns and conventions.
- Add error handling where appropriate.
- Use meaningful names.
- Keep functions focused.

---

## Step 7: Test

1. Run existing tests first.
2. Write new tests for changed behavior.
3. Run the full test suite: `make test` or the project's equivalent.

---

## Step 8: Validate

```bash
make validate-all
```

If that target doesn't exist, try `make lint && make test`.

Fix failures. Commit validation auto-fixes (formatting, generated files) separately.

---

## Step 9: Commit

### Read commit format

If `skills/rules/commit-format/SKILL.md` exists, follow it exactly.

Otherwise, use Conventional Commits:

```
[PROJ-1234 |] type: description

Body explaining what and why.

Co-Authored-By: Claude <noreply@anthropic.com>
Signed-off-by: Your Name <your-email@example.com>
```

**Types:** `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `ci`, `perf`, `style`, `build`

Always use `git commit -s` for DCO sign-off.

### Stage carefully

```bash
git status
git add {specific files}
```

Avoid `git add .` unless you're certain.

---

## Step 10: Push and open PR

### Create branch

```bash
git checkout -b "PROJ-1234"
```

### Find fork remote

```bash
FORK_REMOTE=$(grep "^FORK_REMOTE_LOCAL_NAME=" .env 2>/dev/null | cut -d= -f2)
FORK_REMOTE=${FORK_REMOTE:-fork}
```

### Push and create draft PR

```bash
git push -u "$FORK_REMOTE" "PROJ-1234"

gh pr create \
  --draft \
  --base main \
  --title "PROJ-1234 | type: summary" \
  --body "## Summary
- Changes made

## Related Issue
Resolves PROJ-1234

## Testing
- Test scenarios
"
```

### Monitor CI

```bash
gh pr checks {pr-number}
```

Fix failures, push fixes, continue monitoring.

---

## Step 11: Report

```
Implementation complete

Ticket: PROJ-1234
Changes: {summary}
Tests: all passing
Validation: passed
PR: {url}

Next steps:
1. Review the draft PR
2. Mark as "Ready for Review" when satisfied
```
