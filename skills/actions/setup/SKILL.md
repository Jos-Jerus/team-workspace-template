---
name: setup
description: |
  One-time workspace setup. Interviews the user for whatever context is
  missing (team identity, Jira project, repositories, team roster), writes
  workspace.yaml, .env, and CLAUDE.md, clones the repos, detects each repo's
  commit format from its git history, and verifies integrations. Idempotent:
  skips anything already configured. Triggered by: 'setup', 'set up
  workspace', 'configure workspace', 'connect integrations', 'onboard'.
user_invocable: true
---

# Setup

Turns this freshly cloned template into the team's workspace. Nothing is assumed: everything the workspace knows, either the user tells you or the repos reveal. Run it any time; each pass only fills gaps.

---

## Step 1: Read current state

Before asking anything, inspect what already exists:

```bash
# Which values are already filled in (not placeholders)?
cat workspace.yaml 2>/dev/null
grep -vE '^\s*#|^\s*$' .env 2>/dev/null     # real entries only
grep -nE 'YOUR_|_Example_|your-org|PROJ' CLAUDE.md 2>/dev/null   # leftover placeholders
```

Record for each setting: **filled**, **placeholder**, or **missing**. Never re-ask what is filled.

## Step 2: Interview for what's missing

Ask in this order, batching at most 2-3 short questions at a time. Offer the detected/default option first where one exists; always allow "skip for now".

**Team identity** (if CLAUDE.md still has placeholders):
```
1. What's the team's name?
2. What's the team's Slack channel name? The channel ID is optional — skip it now and fill it in later. Or skip the question entirely.
3. What's the tech stack in one line? (e.g., Golang services, React UI)
```

**Jira** (if `workspace.jira_project` / `jira_instance` are missing):
```
1. What's the Jira project key? (e.g., PROJ)
2. Which Atlassian instance? (default: redhat.atlassian.net)
```
Verify before accepting: `jira issue view {KEY}-1` with jira-cli (fallback `acli jira workitem view {KEY}-1`), or any known ticket. If that fails, ask the user to paste a real ticket key and try that. A project key you could not verify against Jira is recorded but flagged in the final report.

**Repositories** (if the repositories list is empty or placeholder):
```
List the team's repos, one per line, as org/repo (e.g., my-org/my-service).
Mark gitlab-hosted ones with a trailing " gitlab".
```
Verify each: `gh repo view org/repo` / `glab repo view org/repo`. Drop repos that fail both and say so.

**Team roster** (optional — offer to defer):
```
Add team members now? (name, GitHub login, email, role)
Or press Enter to skip — the roster can be filled in later.
```

**Clone configuration:**
```
1. Your GitHub username (for fork remotes)?
   Detect it first with `gh api user --jq .login` when gh is authenticated,
   and offer the detected login as the default.
2. Remote naming: upstream+fork, or origin only (no forks)?
3. Clone over SSH or HTTPS?
```

## Step 3: Write the configuration

Apply every answer to the files, preserving structure:

- **`workspace.yaml`** — `workspace.name`, `jira_project`, `jira_instance`, `team_members`, `repositories` (with `source: github|gitlab`, description, tags)
- **`.env`** — copy from `.env.example` if missing, then set `WORK_DIRECTORY`, `GITHUB_USERNAME`, remote names, `ATLASSIAN_SITE`, `ATLASSIAN_PROJECT`
- **`CLAUDE.md`** — team section, then replace `_Example_`/placeholder rows in the systems and repo tables with the real repos; for each repo add a system-doc row only if a doc exists, otherwise leave a TODO row

Show the user a diff summary of what you wrote. Do not commit — let the user review and commit (or offer to, if they say so).

## Step 4: Clone the repos

```bash
make clone-repos
```

The script reads `.env` and `workspace.yaml` itself and needs no extra packages. If it still fails (private repo, bad remote), fall back to cloning manually with the settings from `.env` and note the failure in the final report.

## Step 5: Detect commit format per repo

For each cloned repo:

```bash
cd {work-dir}/{repo}
git log --oneline -15
git log -10 --format='%s%n%b%n---'
```

Detect: ticket prefix + separator, conventional commit types, `Signed-off-by` (DCO), `Co-Authored-By` trailers, branch naming.

For each repo, show the user what you detected:
```
{repo}: "PROJ-123 | feat: lowercase message", DCO sign-off present.
Commit to this as the team format? (y/n/edit)
```

Write confirmed formats to `skills/rules/commit-format/SKILL.md` (one section per repo if they differ, or one shared section if identical). If a repo has no clear pattern, leave it out and rely on `/implement-ticket`'s per-repo discovery.

## Step 6: Verify integrations

Run all checks in parallel:

```bash
gh auth status 2>&1                    # GitHub
glab auth status 2>&1; true            # GitLab (if any gitlab repos)
jira issue view {KEY}-1 2>&1 | head -3           # Jira (jira-cli; falls back to acli)
git -C {work-dir}/{first-repo} remote -v         # clones + fork remotes
```

For each failure, offer the fix:

| Failure | Fix |
|---|---|
| `gh` not authenticated | `gh auth login` (GitHub.com, HTTPS, browser) |
| `glab` not authenticated | `glab auth login --hostname {host}` |
| Jira CLIs missing | install jira-cli: https://github.com/ankitpokhrel/jira-cli (or acli: https://developer.atlassian.com/cloud/acli/guides/install-acli/), then log in |
| Clone missing | `make clone-repos` |
| No fork remote added | re-run clone or `git remote add` per user's choice |

## Step 7: Final report

```
Setup complete.

Configured:
- workspace.yaml: team, Jira ({KEY} on {instance}), {N} repos
- .env: work dir, remotes, credentials slots
- CLAUDE.md: team section, repo tables
- Cloned: {N} repos to {dir}
- Commit format: detected and recorded for {list}; skipped {list}
- Integrations: GitHub ok, Jira ok, GitLab not needed

Still missing (run /setup again when ready):
- {team roster, unverified Jira key, failed clones, ...}
```

Anything skipped or unverified goes in the "still missing" list, never silently dropped.
