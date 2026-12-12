# Team Context Philosophy

Guidelines for contributing to and maintaining this repo.

## Principles

### 1. Pointers, not copies

Never copy system code, live data, or API responses into this repo. Only provide pointers: repo paths, dashboard URLs, API endpoints, Slack channel IDs. The AI always fetches the real-time source of truth, so the repo doesn't go stale when code changes.

### 2. Let the AI interview you

Don't write a skill document from scratch. Tell Claude you want to teach it a new process, let it ask you questions, and review what it produces. The result is structured for AI consumption and usually more complete than what you'd write manually.

### 3. Force the AI to update itself

At the end of every successful novel workflow, tell Claude to capture what it learned. It opens a PR. This keeps knowledge in the repo where the whole team benefits, not in one person's head.

### 4. Treat the AI as a UI

Every time you find yourself clicking through a web interface (Jira, dashboards, admin panels), ask: "Can I turn this into a skill?" If yes, do it. The skill becomes a faster, more consistent interface than the GUI.

### 5. Keep it clean

A messy team context causes hallucinations and wrong answers with high confidence.

- Review and prune regularly.
- System docs follow the template in `skills/knowledge/repo-intro/TEMPLATE.md`.
- Remove dead skills rather than leaving them to pollute routing.

## Anti-patterns

| Don't | Do instead |
|-------|------------|
| Write massive docs upfront | Build incrementally |
| Copy code or data into the repo | Use pointers |
| Save system knowledge to memory | Commit to the repo via PR |
| Let skills rot | Prune quarterly |
| Overload CLAUDE.md | Put details in subsystem files |

## What belongs where

| Content type | Location |
|-------------|----------|
| How the repo works, team identity | `CLAUDE.md` |
| System architecture, entry points | `skills/knowledge/repo-intro/` |
| Stable lookup data | `skills/knowledge/` |
| Repeatable workflows | `skills/actions/*/SKILL.md` |
| Code-level conventions | That code repo's `CLAUDE.md` |
| User preferences | Memory |
