---
name: migration-extract
description: Extract data from a source SaaS system into interim files for a migration, resumable and reconciled. Use when building or running an extract, downloading attachments, taking a delta since the last pull, or checking that an extract is complete.
---

# Extract to interim files

Goal: every object in scope is on disk under `data/`, complete and proven complete, without changing the source.

Read the source's system profile first (`docs/systems/<source>.md`). If it does not exist, run `migration-discover`.

## Design rules for the extract tool

- **One command per object,** driven by a registry (object short name, endpoint, filter). No host name in code.
- **Raw first.** Write each page as received (for example NDJSON), then derive CSV. The raw file is the truth.
- **Resumable.** Keep a checkpoint (last id) per run; an interrupted run continues.
- **Run folders.** `data/exports/<object>/<UTC timestamp>/` with a `manifest.json`: query, expected count, rows written, rows hidden by access rules, pages, start and end time, errors, status.
- **Count before you pull.** Get the expected count from the independent count endpoint and log it.
- **Limits.** Respect the profile's page size, concurrency and retry rules. Stop on 401 and 403.
- **Parent lists.** For child objects, accept a file of parent ids and split it into chunks that fit the query length. Check first that the filter field is not silently ignored.
- **All fields first.** Narrow the field list only after the mapping is settled.
- **CSV convention:** UTF-8, every field quoted, embedded newlines kept, id column first, other columns in a stable order.
- **Guards:** refuse to write outside `data/`; refuse if git does not ignore the output; block two runs of the same object at once.
- **Logs:** ids, counts and status codes only.

## Files and attachments

- List the metadata first, then download to one shared store keyed by the file's source id: `data/files/<id>/<name>`.
- Check each file's size, and its hash when the source gives one. A mismatch is a failure.
- Reuse a file that is already in the store with the same id, size and hash. Download ahead of cutover; fetch only the new files on the day.
- Ask before a full download, and run it off-peak.

## Reconciliation (the definition of done)

Write a reconciliation command that needs no credentials and reads only the run folders. It fails when:

- rows written plus rows hidden differ from the expected count;
- an id is duplicated;
- a date has the wrong format;
- long text in the CSV differs from the raw value;
- a stored file has the wrong size or hash.

It warns on: children whose parent is not in the extract, references to users or contacts that are not in the extract.

Run it after every full extract. Output counts and ids only.

## Deltas and refreshes

- A delta is a pull filtered on the update time since the last pull's start. Record that time in the manifest.
- After a refresh of a test copy, list children again. Do not reuse old child listings: ids can change and rows that were hidden can appear.
- When a fresh partial listing is laid over a full one, write the result as a new run folder marked as merged, and never use it for downloads.

## Tests

Test the extract against a local fake of the source API. Tests never call the real system.

## Record

Add a dated paragraph to `AGENTS.md`: source copy date, counts per object, the reconciliation result, findings.
