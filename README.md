# Team Workspace Template

A starter kit for teams using Claude Code as a development workflow tool. This template gives your team a shared, version-controlled knowledge base that Claude loads automatically, so every session starts with full team context.

## What you get

- **`CLAUDE.md`** — always-loaded team instructions that route Claude to the right system doc, skill, or convention for each task
- **System docs** (`skills/knowledge/repo-intro/`) — one per owned service, with architecture, make targets, and contributing guidelines
- **Skills** (`skills/actions/`) — automated workflows like `/implement-ticket` (Jira ticket to draft PR in one command)
- **Commit rules** (`skills/rules/commit-format/`) — filled in by `/setup` from each repo's actual git history
- **`/setup`** (`skills/actions/setup/`) — interviews the team, writes `workspace.yaml`/`.env`/`CLAUDE.md`, clones repos, verifies integrations
- **Team roster** (`workspace.yaml`) — single source of truth for members, repos, Jira config

## Quick start

1. **Create your workspace repo from this template:**
   ```bash
   gh repo create my-team-workspace --template Jos-Jerus/team-workspace-template --public --clone
   cd my-team-workspace
   ```
   (Or fork/copy the template — the repository contents are the same.)

2. **Run setup — everything else follows from it:**
   ```bash
   # In Claude Code, from the repo root:
   /setup
   ```
   It interviews you for what's missing (team identity, Jira project, repos, roster), writes `workspace.yaml`, `.env`, and `CLAUDE.md`, runs `make clone-repos`, detects each repo's commit format from its git history, and verifies integrations. Re-run `/setup` any time to fill gaps; it never re-asks what's already configured.

Skills are visible to Claude Code through `.claude/skills/` symlinks, which are committed in the template — `/setup` and `/implement-ticket` work right after cloning, no local setup.

3. **Add system docs** (at your own pace):
   - Copy `skills/knowledge/repo-intro/TEMPLATE.md` to `skills/knowledge/repo-intro/{repo}/SKILL.md`
   - Fill in architecture, key files, make targets, validation steps

## The implement-ticket workflow

The included `/implement-ticket` skill automates the full flow:

```
/implement-ticket PROJ-1234
```

1. Reads the Jira ticket (via jira-cli, `acli`, or you paste it)
2. Transitions to "In Progress"
3. Finds the target repo (from the ticket, cwd, or by asking)
4. Learns the repo's conventions from the repo itself: validation command (Makefile/CI), commit format (git history), branch naming, push target
5. Plans implementation (with your approval)
6. Writes code and tests
7. Runs the discovered validation command
8. Commits in the repo's own format (DCO sign-off if the history shows it)
9. Pushes and opens a draft PR, monitors CI until green

It requires no config file and interviews you only when the repo can't answer.

Also available as a standalone, zero-config skill — one command installs it for Claude Code, Codex, OpenCode, and Cursor:

```bash
curl -fsSL https://raw.githubusercontent.com/Jos-Jerus/implement-ticket/main/install.sh | bash
```

Source: https://github.com/Jos-Jerus/implement-ticket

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

Then expose it to Claude Code and add it to routing:

```bash
ln -s ../../skills/actions/my-skill .claude/skills/my-skill
```

Finally, add a row to the task routing table in `CLAUDE.md`.

## Credits

Developed by the Assisted Migration team at Red Hat. Based on the [migration-planner-workspace](https://github.com/kubev2v/migration-planner-workspace) pattern.
