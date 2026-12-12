---
name: connect
description: |
  Check and set up integrations for your local environment (Jira, GitHub,
  GitLab). Run after cloning the workspace repo. Idempotent.
  Triggered by: 'connect', 'check integrations', 'setup integrations'.
user_invocable: true
---

# Connect Integrations

Checks which external services are connected and guides you through setting up missing ones.

---

## Step 1: Check status

Run all checks in parallel:

```bash
gh auth status 2>&1                              # GitHub
glab auth status 2>&1; true                      # GitLab
acli jira workitem view PROJ-1 2>&1 | head -3    # Jira (acli)
```

Also check `.env` for required variables:
```bash
grep -E "^(GITHUB_USERNAME|ATLASSIAN_)" .env 2>/dev/null
```

---

## Step 2: Show status

```
Integration status:
  GitHub (gh):    connected / not connected
  GitLab (glab):  connected / not connected / not needed
  Jira (acli):    connected / not connected
  .env:           configured / missing variables
```

---

## Step 3: Fix missing integrations

### GitHub CLI

```bash
gh auth login
# Follow prompts: GitHub.com, HTTPS, authenticate via browser
```

### GitLab CLI

```bash
glab auth login --hostname gitlab.example.com
```

### Jira (Atlassian CLI)

Install `acli`:
```bash
# macOS
brew install atlassian/tap/acli

# Linux
curl -LO "https://acli.atlassian.com/linux/latest/acli_linux_amd64/acli"
chmod +x ./acli && mv ./acli ~/.local/bin/
```

Configure:
```bash
acli jira auth login
# Site URL: https://your-company.atlassian.net
# Auth method: API token
# Email: your-email@example.com
# Token: (generate at https://id.atlassian.com/manage-profile/security/api-tokens)
```

### .env

```bash
cp .env.example .env
# Edit .env with your values
```

---

## Step 4: Verify

Re-run the checks from Step 1 to confirm everything works.
