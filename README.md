# open-skills

A collection of [Claude Code skills](https://code.claude.com/docs/en/skills) for sharing.

## Skills

| Skill | Description |
|---|---|
| [change-management](skills/change-management/) | Structured discover-spec-approve-act workflow: gathers requirements via questions, writes a formal spec to `docs/specs/`, and gets approval before implementation. Invoke with `/change-management` or `/spec`. |

## Installation

Install with the [skills CLI](https://github.com/vercel-labs/skills) — it auto-detects your installed agents (Claude Code, Codex, Kiro CLI, Cursor, and many more) and installs to all of them:

```sh
# List available skills
npx skills add agentgill/open-skills --list

# Install a specific skill
npx skills add agentgill/open-skills --skill change-management

# Install everything, targeting specific agents
npx skills add agentgill/open-skills --all -a claude-code -a codex -a kiro-cli
```

Skills are installed to `.agents/skills/` and symlinked into each agent's directory (`.claude/skills/`, `.codex/skills/`, `.kiro/skills/`, …).

### Manual install (Claude Code)

```sh
# Personal (available in all projects)
cp -R skills/change-management ~/.claude/skills/

# Project (available in one repo)
cp -R skills/change-management path/to/repo/.claude/skills/
```
