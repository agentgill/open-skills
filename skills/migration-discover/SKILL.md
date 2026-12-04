---
name: migration-discover
description: Learn a SaaS system that is the source or target of a data migration and write its system profile, data dictionary and questions for its administrators. Use when starting work against a new system or environment, when an API behaves unexpectedly, or when asked to profile, size or document a source or target system.
---

# Discover a system

Goal: `docs/systems/<system>.md` (from `assets/system-profile.md` in the `migration-init` skill) filled with facts you checked, so that no later step relies on a guess.

Work from small to large. Stop and report on an authentication or permission error; do not retry it.

## Steps

1. **Read the documentation you were given** before any call. If the documentation and the system disagree, record the conflict and ask; do not pick one silently.
2. **Connectivity:** one cheap read with the service account. Record the account's roles.
3. **Counts:** for each object in scope, get the count of matching rows from an independent count or aggregate endpoint. Log it.
4. **One page per object,** all fields. Record the shape: ids, references, dates, long text, files.
5. **Data dictionary:** every column of every object in scope, with type, whether the API returns it, and a sample of how full it is. Write it under `docs/`.
6. **Probe the traps** (list below) and write each result in the profile.
7. **Questions for the administrators:** number them, keep them in one file, record the date asked and the answer.

For a target system, also fill the Write section of the profile: describe each target object as the migration account sees it (which fields it can create and update), not as an administrator sees it.

## Traps to probe on every system

- **Unknown filter fields.** Some APIs ignore a condition on a field that does not exist and return every row. Before you rely on a filter field, check that it is a real column and that the count changes.
- **Rows hidden by access rules.** A page can be short, and a count can be lower, without an error. Compare the count header, the aggregate count and the rows received. Record the gap; it can change when the administrators change a role.
- **Paging.** Offset paging is often slow and can skip rows while data changes. Prefer keyset paging on a stable id, or a bulk export job.
- **Archive and history tables.** Old records can move to another table or object, and their child rows can be re-pointed. The complete set is then a union.
- **Files.** Check how attachments link to their parent, whether the same file is stored many times (signature logos), and whether size and hash are available to verify a download.
- **System actors.** Records created by the platform itself carry a pseudo-user. Decide what it maps to in the target.
- **Dates.** Record the format and time zone. Keep source values unchanged in the interim files.
- **Clones and refreshes.** Check whether record ids survive a refresh of a test copy. Never assume child ids do.
- **Environment differences.** The same permission set or setting can differ between test, UAT and production. List what to re-check from the system before each load.

## References

Starter notes for common systems are in `references/`. They are a starting point, not a substitute for checking: `servicenow.md`, `salesforce.md`, `workday.md`.

## Done when

The profile has no empty heading (each is a fact or "not checked"), the data dictionary exists, counts are logged for every object in scope, and the open questions are listed. Record the discovery in `AGENTS.md` with the date.
