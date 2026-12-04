---
name: migration-init
description: Set up a new data migration repository between two SaaS systems. Use at the start of a migration project, or when asked to scaffold, bootstrap or initialise a migration repo, its AGENTS.md, decision log, data-sensitivity rules or config files.
---

# Set up a migration repository

Goal: a repository in which an engineer and an agent can work safely from the first day, and in which every later skill finds what it needs.

## Ask first (only what you cannot find)

1. Source system and target system (name, and which environments exist: dev, test, UAT, production).
2. What data is in scope, in business words (for example cases with their notes, emails and files).
3. Who decides business questions, and who may see personal data.
4. Does the data hold personal or special category data? Assume yes if nobody knows.
5. Cutover date, if one exists.

## Create

Copy the files in `assets/` and fill the placeholders:

| File | Purpose |
|---|---|
| `AGENTS.md` (from `assets/AGENTS.md`) | Goal, scope table, rules, and the dated record of decisions and runs. |
| `docs/systems/<system>.md` (from `assets/system-profile.md`) | One per system. Filled by `migration-discover`. |
| `.gitignore` (from `assets/gitignore`) | `data/` and `.env` are never committed. |
| `.env.example` (from `assets/env.example`) | Names of the credentials, no values. |
| `config/exclusions.csv`, `config/value_map.csv`, `config/identity_overrides.csv` | Header rows only. Filled by `migration-decisions`. |
| `src/`, `tests/`, `data/` (ignored), `docs/` | Code, tests, extract output, documents. |

## Rules to write into AGENTS.md (do not weaken them)

- **Data:** all extract and load output goes under `data/`, which git ignores. A script refuses to run if its output folder is outside `data/` or is not ignored. Keep `data/` out of cloud sync.
- **Credentials:** from environment variables or `.env` only. Never in code, logs, command lines or commits.
- **Logs and chat:** counts, record ids, table names and status codes only. Never names, addresses, message text or file content.
- **Source system:** read-only. Never call a write endpoint on the source.
- **Target environments:** name each environment and its login alias. State which ones need an explicit request for every run (UAT and production always do). State which account performs writes (a dedicated migration account, so migrated records are easy to tell apart).
- **Production:** every step is a dry run first; nothing is deleted without the owner's agreement.
- **Dependencies:** state the language and whether third-party packages are allowed.

## Check before you finish

- `git check-ignore data/x` succeeds and `git status` shows no file under `data/`.
- `AGENTS.md` has the scope table and the rules, and the "Record" section is present and empty.
- Tell the user what you created and what the next skill is (`migration-discover`).
