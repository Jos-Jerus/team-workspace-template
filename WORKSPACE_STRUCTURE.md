# Workspace Structure

## Directory layout

```
team-workspace/
├── CLAUDE.md                           # Always-loaded team instructions
├── PHILOSOPHY.md                       # Contributing philosophy
├── WORKSPACE_STRUCTURE.md              # This file
├── workspace.yaml                      # Team roster, repos, Jira config
├── .env.example                        # Environment template
├── .env                                # Local config (gitignored)
├── Makefile                            # Clone repos, utilities
├── skills/
│   ├── actions/                        # Automated workflows (skills)
│   │   ├── implement-ticket/SKILL.md   # Jira ticket to PR
│   │   └── .../SKILL.md               # Add more skills here
│   ├── knowledge/                      # Reference data
│   │   ├── repo-intro/                 # System docs (one per service)
│   │   │   ├── TEMPLATE.md             # Template for new system docs
│   │   │   └── my-service/SKILL.md     # Example system doc
│   │   ├── team.md                     # Team contacts
│   │   └── git.md                      # Git platforms, conventions
│   ├── rules/                          # Enforced conventions
│   │   └── commit-format/SKILL.md      # Commit message format
│   ├── config/                         # Skill configuration
│   └── tools/                          # Setup and integration skills
│       └── connect/SKILL.md            # Connect external services
└── work/                               # Cloned repos (gitignored)
    ├── my-service/
    └── my-frontend/
```

## Setup

1. **Clone this repo.**

2. **Configure `.env`:**
   ```bash
   cp .env.example .env
   # Edit .env with your GitHub username, Jira credentials, etc.
   ```

3. **Clone your team's repos:**
   ```bash
   make clone-repos
   ```

4. **Connect integrations:**
   Run `/connect` in Claude Code to check and set up Jira, GitHub, GitLab, Slack, etc.

## Adding a system doc

1. Copy `skills/knowledge/repo-intro/TEMPLATE.md` to `skills/knowledge/repo-intro/{repo-name}/SKILL.md`.
2. Fill in the architecture, key files, make targets, and contributing guidelines.
3. Add a row to the systems table in `CLAUDE.md`.

## Adding a skill

1. Create `skills/actions/{skill-name}/SKILL.md` with frontmatter (`name`, `description`, `user_invocable: true`).
2. Write the workflow steps.
3. Add a row to the task routing table in `CLAUDE.md`.

## Adding a team member

1. Add their entry to `workspace.yaml` under `team_members`.
2. Have them clone the repo, run `cp .env.example .env`, configure, and run `make clone-repos`.
