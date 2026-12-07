# open-skills

A collection of [Claude Code skills](https://code.claude.com/docs/en/skills) for sharing.

## Skills

| Skill | Description |
|---|---|
| [change-management](skills/change-management/) | Structured discover-spec-approve-act workflow: gathers requirements via questions, writes a formal spec to `docs/specs/`, and gets approval before implementation. Invoke with `/change-management` or `/spec`. |
| [migration-init](skills/migration-init/) | Set up a data migration repository between two SaaS systems: `AGENTS.md` with a dated decision record, data-sensitivity rules, config files, system profile template. |
| [migration-discover](skills/migration-discover/) | Profile a source or target system: counts, data dictionary, the traps to probe, questions for its administrators. Starter notes for ServiceNow, Salesforce and Workday. |
| [migration-extract](skills/migration-extract/) | Extract source data into interim files, resumable, with an attachment store and a reconciliation report as the definition of done. |
| [migration-decisions](skills/migration-decisions/) | Turn business answers into dated decisions and committed config (exclusions, value maps, overrides). |
| [migration-identity](skills/migration-identity/) | Resolve users, owners and contacts before any record loads, with a pre-load gate. |
| [migration-load](skills/migration-load/) | The load protocol for any object: dry run, proof on 5, stop for a go-ahead, the rest, read-back of every field. |
| [migration-review-files](skills/migration-review-files/) | Review workbooks for business stakeholders (held records, mappings, deltas, results) without leaking personal data. |
| [migration-cutover](skills/migration-cutover/) | Cutover runbook from the rehearsal, the cutover itself, and post-live loads and hypercare. |
| [migration-retrospective](skills/migration-retrospective/) | Timeline by phase, session time, token usage and estimated API cost of an AI-assisted migration. |

### SaaS data migration set

The nine `migration-*` skills are one set for an engineer who uses an AI coding agent to migrate data between any two SaaS systems (for example ServiceNow to Salesforce, or Workday to Salesforce). They hold the method, not the code of one project: each system is described once in a system profile that `migration-discover` writes, so a new system needs a new profile, not a new skill. Use them in the order of the table: init, discover, extract, decisions, identity, load, review-files, cutover, retrospective.

```sh
# Install the whole set
npx skills add agentgill/open-skills --skill migration-init --skill migration-discover --skill migration-extract --skill migration-decisions --skill migration-identity --skill migration-load --skill migration-review-files --skill migration-cutover --skill migration-retrospective --skill change-management
```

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
