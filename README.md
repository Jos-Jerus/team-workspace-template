# Team Workspace Template

A starter kit for teams using Claude Code as a development workflow tool. This template gives your team a shared, version-controlled knowledge base that Claude loads automatically, so every session starts with full team context.

## What you get

- **`CLAUDE.md`** — always-loaded team instructions that route Claude to the right system doc, skill, or convention for each task
- **System docs** (`skills/knowledge/repo-intro/`) — one per owned service, with architecture, make targets, and contributing guidelines
- **Skills** (`skills/actions/`) — automated workflows like `/implement-ticket` (Jira ticket to draft PR in one command)
- **Commit rules** (`skills/rules/commit-format/`) — enforced Conventional Commits + DCO sign-off
- **Integration setup** (`skills/tools/connect/`) — guided setup for Jira, GitHub, GitLab
- **Team roster** (`workspace.yaml`) — single source of truth for members, repos, Jira config

## Quick start

1. **Fork or copy this template** to your GitHub/GitLab org.

2. **Customize `workspace.yaml`:**
   - Set your team name, Jira project key, and Atlassian instance
   - Add your team members
   - List your repositories

3. **Customize `CLAUDE.md`:**
   - Update the team section (name, Slack channel, tech stack)
   - Fill in the systems table (one row per owned service)
   - Add task routing for your skills

4. **Add system docs:**
   - Copy `skills/knowledge/repo-intro/TEMPLATE.md` to `skills/knowledge/repo-intro/{repo}/SKILL.md`
   - Fill in architecture, key files, make targets, validation steps

5. **Configure `.env`:**
   ```bash
   cp .env.example .env
   # Set GITHUB_USERNAME, ATLASSIAN_SITE, etc.
   ```

6. **Clone repos:**
   ```bash
   make clone-repos
   ```

7. **Connect integrations:**
   ```bash
   # In Claude Code:
   /connect
   ```

## The implement-ticket workflow

The included `/implement-ticket` skill automates the full flow:

```
/implement-ticket PROJ-1234
```

1. Reads the Jira ticket (via `acli`, MCP, or REST)
2. Transitions to "In Progress"
3. Locates repo, loads system doc
4. Plans implementation (with your approval)
5. Writes code and tests
6. Runs `make validate-all`
7. Commits with DCO sign-off
8. Pushes to fork, opens draft PR
9. Monitors CI

Also available as a standalone plugin: `claude plugin install github:kubev2v/implement-ticket-plugin`

## Philosophy

See `PHILOSOPHY.md` for the principles behind this approach:
- Pointers, not copies
- Let the AI interview you
- Force the AI to update itself
- Treat the AI as a UI
- Keep it clean

## Adding skills

Create `skills/actions/{name}/SKILL.md` with frontmatter:

```yaml
---
name: my-skill
description: "What this skill does. Triggered by: 'keyword1', 'keyword2'."
user_invocable: true
---

# My Skill

Steps...
```

Then add a row to the task routing table in `CLAUDE.md`.

## Credits

Developed by the Assisted Migration team at Red Hat. Based on the [migration-planner-workspace](https://github.com/kubev2v/migration-planner-workspace) pattern.
