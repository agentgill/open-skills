---
name: migration-load
description: Load migrated records into a target SaaS system safely - dry run, proof on 5 records, stop for a go-ahead, the rest, read-back of every field. Use when building a loader, before any insert, update or delete in a target environment, when correcting loaded records, or after a load command was interrupted.
---

# The load protocol

Goal: every write to the target is planned, small first, approved step by step, and proven by reading the records back.

Read the target's system profile first. Check the prerequisites from the system itself (permissions of the migration account, settings that differ by environment), not from memory or from another environment.

## The sequence, for every object and every environment

1. **Dry run.** The loader plans without writing: per record `create`, `skip_exists`, `held` (with the reason), `excluded`, and warnings. Report the counts.
2. **Proof on 5.** Write 5 records. Read them back and compare every field with the file sent. Report.
3. **STOP.** Wait for the owner's go-ahead. This applies in test environments too.
4. **The rest.** Write the remaining records.
5. **Read-back.** Read all loaded records from the target and compare every field. Check side effects: records the platform created itself (tasks, emails, notifications), fields it changed, parent records it modified.
6. **Repeat dry run.** It must plan nothing.
7. **STOP,** then each follow-up job (second-pass links, corrections, deletes) on its own go-ahead.

One go-ahead covers one step. A go-ahead for one environment does not cover the next.

## Loader design rules

- **Dry run is the default.** Writing needs an explicit flag; production needs a second explicit flag.
- **Re-run key.** Every loaded record carries the source id in a unique field. A re-run skips what exists.
- **Insert only by default.** Updating loaded records is a separate mode that never touches fields users may have changed, and saves the old values first.
- **Reads decisions from config** and identities from the gate output (`migration-decisions`, `migration-identity`). An unmapped value or unresolved person holds the record; nothing is guessed.
- **Parents before children,** self-references in a second pass.
- **Audit fields at create.** Created date and creator can usually be set only on insert. Decide them before the first load; they cannot be fixed later without delete and re-create.
- **Limits.** Cut over-long text to the target's limit in bytes, not characters; mark it and attach the full text. Check lengths, required fields and duplicates before sending.
- **Explicit file format** for bulk jobs (delimiter, line ending, encoding).
- **Test environments:** mask email addresses so nothing reaches a real person. Production loads real values.
- **Output per run** under `data/`: the plan, the file sent, the result, a manifest with the environment, mode and counts. Never record content in logs.
- **Fail loudly on a broken promise:** if a check the business relies on is false after the load (for example a visibility flag), the run fails.

## After an interrupted or stopped command

A bulk job may already be submitted, and the platform completes it. Before you say what happened:

1. List the target's recent jobs.
2. Count the records in the target.
3. Then report, and state plainly what was written.

## Deletes

Only with the owner's agreement for that delete. Save the ids and values first. Know the cascade and the recycle-bin period. Records owned by other users may not be deletable by the migration account: list what remains.

## Data that changed between preparation and load

In a live target, read the target again just before the main load and re-check every row against it.

## Report after each step

Counts: planned, written, failed (with error codes), held by reason; the job ids; the read-back result; what is not done. Then add the dated paragraph to `AGENTS.md`.
