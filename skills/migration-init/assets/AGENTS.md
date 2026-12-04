# AGENTS.md: <project name> data migration

## Goal

Migrate <data in business words> from **<source system>** to **<target system>**: extract it into interim files under `data/` and load those into the target.

**Current phase (<date>):** <one paragraph: what is done, what is next>.

The dated paragraphs under "Record" are the history of decisions and runs. A later paragraph replaces an earlier one where they differ.

## Objects in scope

| # | Data | Source object | Source filter | Target object | Links to parent by |
|---|------|---------------|---------------|---------------|--------------------|
| 1 | | | | | |

Out of scope (with the date and who decided): <list>.

## Systems

- Source profile: `docs/systems/<source>.md`
- Target profile: `docs/systems/<target>.md`

| Environment | Login alias | Use | Needs an explicit request per run |
|---|---|---|---|
| <dev/test> | | rehearsal | no |
| <UAT> | | business test | yes |
| <production> | | live | yes, each step |

Writes to the target go only through <migration account alias>.

## Data sensitivity

<Copy the rules from the migration-init skill. State who may see personal data.>

## Working conventions

- Tooling: <language, packages allowed or not>, tests in `tests/`.
- Every extract and load is re-runnable and resumable.
- Load protocol: dry run, proof on 5 records, stop for a go, the rest, read-back. One go covers one step.
- Ask first before: bulk file downloads, raising concurrency, pointing at another instance, any delete.

## Record

<Dated paragraphs. Format: **Short title (date, who decided or asked):** what was decided or run, the counts, the job ids, where the files are, what is still open.>
