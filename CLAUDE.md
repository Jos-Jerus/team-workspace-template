# Team Workspace

## Purpose

This repo is the team's **workspace and knowledge base** — combining project configuration with a centralized, version-controlled knowledge base designed for AI-first consumption. It transforms Claude from an isolated tool into a team member that understands your systems, workflows, conventions, and tribal knowledge.

Everything here is structured for **progressive disclosure**: Claude loads only what's needed for the current task, not the entire knowledge base. This file is always loaded. Everything else is loaded on demand.

For the philosophy behind this approach, see `PHILOSOPHY.md`. For the full directory layout, see `WORKSPACE_STRUCTURE.md`.

## Quick start

```bash
# 1. Create your workspace repo from this template and clone it
gh repo create my-team-workspace --template Jos-Jerus/team-workspace-template --public --clone
cd my-team-workspace
```

2. **Run `/setup` in Claude Code — from the repo root.** It interviews the team for
what's missing (team identity, Jira project, repos, GitHub username), writes
`workspace.yaml`, `.env`, and `CLAUDE.md`, clones the repos, detects each repo's
commit format from its git history, and verifies integrations. No manual editing
needed; re-run any time to fill gaps.

## Reference files

| File | Contains |
|------|----------|
| `workspace.yaml` | Team roster (names, logins, emails), repo list, Jira project |
| `skills/knowledge/team.md` | Team reference and contacts |
| `skills/knowledge/git.md` | Git platforms, org info, branch conventions |

## Systems reference

Load the relevant file when working on a system-specific task.

<!-- Add your systems here. One row per owned service. -->

| System | File |
|--------|------|
| _Example: Backend API_ | `skills/knowledge/repo-intro/my-backend/SKILL.md` |
| _Example: Web UI_ | `skills/knowledge/repo-intro/my-frontend/SKILL.md` |

## Task routing

| Task type | Start with |
|-----------|-----------|
| First-time setup | `/setup` (interviews the team and writes the config; also fixes integrations) |
| Ticket implementation | `/implement-ticket` (plugin or `skills/actions/implement-ticket/`) |
| Commit formatting | See `skills/rules/commit-format/SKILL.md` |

<!-- Add more skills as your team builds them:
| Brainstorming | `/brainstorm` |
| Code review | `/code-review` |
| Release | `/release` |
| Morning brief | `/good-morning` |
| Retrospective | `/retro` |
-->

## This repo has no application code

This repo contains workspace configuration, skills, system docs, and reference data. Code repositories are cloned under the `WORK_DIRECTORY` path defined in `.env`.

When the user asks to build, fix, or debug something, the work happens in the relevant code repo:

<!-- Update this table with your repos -->

| Domain | Code repo | System doc |
|--------|----------|------------|
| _Backend API_ | `your-org/my-backend` | `skills/knowledge/repo-intro/my-backend/SKILL.md` |
| _Web UI_ | `your-org/my-frontend` | `skills/knowledge/repo-intro/my-frontend/SKILL.md` |

## Team

- **Team:** _YOUR_TEAM_NAME_
- **Tech stack:** _e.g., Golang (services), React (UI), running on OpenShift_
- **Slack:** _#your-team-channel (CHANNEL_ID)_
- **Jira:** Project _PROJ_ on _your-instance.atlassian.net_
- **Team roster:** See `workspace.yaml` under `team_members`

## Knowledge routing

When you learn something new during a task, route it to the right place:

| What you learned | Where it goes |
|-----------------|---------------|
| System behavior, API quirk, failure mode | `skills/knowledge/repo-intro/<system>/SKILL.md` |
| Skill improvement, missing step | The skill's `SKILL.md` |
| Team convention, workflow rule | This file or `skills/knowledge/` |
| User's personal preference | Memory (Claude's auto-memory) |
| Ephemeral task state | Tasks/plans (session-scoped) |

**Save system and team knowledge to the repo, not to memory.** Memory is for individual user preferences only. Anything about the team, its tech stack, how systems work, or how workflows run belongs in git where the whole team benefits.

## Content boundary

If the content would break when the code it describes changes, it belongs in that code's repo. If it's useful regardless of which repo you're in, it belongs here.

- **Pointers, not copies** — link to code repos, API specs, dashboards. Never duplicate live data or code.
- **Progressive disclosure** — system-specific details belong in `skills/knowledge/repo-intro/`, not here.

## Global agent directives

- **Subagent context:** Every agent or subagent you spawn must first read this file and the relevant system doc before doing any work. Include this instruction in the agent prompt.
- **Be concise:** Brief, direct communication. Skip boilerplate.
- **Load context proactively:** When a task mentions a system, load its system doc without being asked.
- **Safety first:** Ask for confirmation before mutating API calls, DB writes, git pushes, and message sends.
- **Git commits:** Read `skills/rules/commit-format/SKILL.md` and follow it. Always use `git commit -s` (DCO sign-off).
- **Self-improvement:** When a workflow produces a non-obvious learning, suggest capturing it in the repo.
