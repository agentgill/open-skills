---
name: migration-review-files
description: Produce review files for business stakeholders during a data migration - held records with reasons, value and queue mappings to confirm, changes since the last pull, load results - without leaking personal data. Use when a stakeholder must decide or confirm something about specific records, or when asked for a workbook, list or status report of the migration.
---

# Review files for the business

Goal: the person who decides gets one clear file with the records, the reason and a column to answer in; nobody else sees personal data.

## Where personal data may appear

| Place | Content allowed |
|---|---|
| Chat, logs, tickets, commits, the decision record | Counts, record ids, error codes |
| Review files under `data/` and in the agreed restricted folder | Names and other personal data, for the named reviewers only |

Ask once who the reviewers are and which restricted folder to use. Record both in `AGENTS.md`. Copy a file to the folder after every change and verify the copy.

## File design

- **One workbook per question.** Name: `<Subject>-<date>.xlsx`.
- **Sheet 1 is a summary:** what the file is, counts per group, what each group means, what the reviewer must do, and the sentence "Nothing was changed" when that is true.
- **One row per record or person.** First the group or reason, then what identifies the record to a business reader (number, name), then the facts needed to decide, then the technical id.
- **An answer column** with fixed values (`Include`: Yes or No; or a value to choose). The loader reads the answers back from the file by id.
- **Reasons in business words** ("the email address is already on another account"), not error codes.
- **Sort by group, then name. Freeze the header. Filter on.**
- **Leave out noise:** differences in capitals or invisible characters are not shown as changes.
- **Do not regenerate a file that holds the reviewer's answers.** Write a new file.

## The common files

| File | Rows | Decision asked |
|---|---|---|
| Held records | Records not loaded, with the reason | Load, leave out, or the missing value |
| Mapping review | Source value, proposed target value, record count | Confirm or correct |
| Match review | Pairs matched on weaker evidence (email, name) | Same person or not |
| Changes since the last pull | New records; loaded records with new activity | Include or not |
| Load results | Loaded and held, with reason | For the record |

## Status reports

Counts only, so they can be shared widely: scope, loaded, held by reason, open questions with owners, next steps. Keep the date and time of the position at the top.

## Scripts

Keep each generating script next to its output, so the file can be rebuilt. The script prints counts only.
