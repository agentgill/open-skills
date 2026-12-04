---
name: migration-cutover
description: Write and run the cutover runbook of a data migration, and the loads after go-live (delta, hypercare). Use when planning the production cutover, rehearsing it, running it step by step, loading changes made in the source after cutover, or checking production issues during hypercare.
---

# Cutover and after

Goal: the production run is a repeat of a rehearsal that already passed, with stop points, and the weeks after go-live do not damage live data.

## Before cutover

1. **Rehearse end to end** in the environment closest to production, from extract to read-back, with the same commands. Time each step.
2. **Write the runbook** (`docs/cutover-runbook.md`) from the rehearsal, not from the plan:
   - Part per stage: prerequisites, extract, reconcile, identities, each object's load, files, final checks.
   - Each step: the exact command, the expected result, the check, and **STOP** where the owner must approve.
   - What to do when a step fails, and what "stop the cutover" means.
3. **Prerequisite checks from the production system,** each as a read-only command: migration account permissions, audit-field permission, automation bypass, settings that differed between environments, storage, queues and owners, default values. A prerequisite stated by a person is confirmed from the system.
4. **Pre-download files** to the shared store. On the day only the new files are fetched.
5. **Freeze the rules.** Config changes after the rehearsal go through a dry run in the rehearsal environment first.

## On the day

- Extract from the cutover copy; record its time. Reconcile before any load.
- Follow the runbook in order. Every load uses the protocol in `migration-load`.
- Write findings into the runbook as they occur (for example a table lock that forces one job at a time).
- Keep a position line: loaded, held by reason, not done.
- End with a read-back of the whole position from the target, and a status report with counts only.

## After go-live: users now work the records

The rules change, because the target is live:

- **Never overwrite a loaded record.** No update mode on live records. Add only what is new (new records, new child records).
- **A status or field change on a live record is a separate, explicit decision** by the business owner; save the old values first.
- **Delta since cutover:** pull what changed in the source since the cutover copy, write the review file (`migration-review-files`), and load only what the business marks. Children of records that are already loaded: list only the new ones, because ids of old children can differ on a refreshed copy and would load twice.
- **Step by step.** The owner approves each step. Nothing is changed in production without checking first.
- **Other integrations are live.** Records they own are theirs: do not update them without agreement.

## Hypercare checks

For a reported problem, start read-only: compare the source, the interim files and the target by counts and ids. Common result: the data is there but in a different place than the user expects. Report what was found, what is a decision for the business, and what was not checked.

## Record

Each day of the cutover and each post-live load gets its dated paragraph in `AGENTS.md`: steps, counts, job ids, held records, open points.
