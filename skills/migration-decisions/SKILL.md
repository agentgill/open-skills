---
name: migration-decisions
description: Record a business or technical decision of a data migration and turn it into committed config (exclusions, value maps, overrides). Use when a stakeholder answers a question, when a scope or mapping rule changes, when records are held for a missing decision, or when asked to update the decision log or AGENTS.md record.
---

# Decisions as dated config

Goal: every rule the migration follows can be traced to a dated decision, and changing a rule means changing a config row, not code.

## When a decision arrives

1. **Write it in the record** (`AGENTS.md`, section Record), as one paragraph:
   `**Short title (decided by <role>, <date>):** the rule in one or two sentences; what it replaces; its measured effect (counts); what is still open.`
   Use roles or first names as the project allows. Never put personal data of the data subjects in the record.
2. **If it replaces an earlier decision, say so** in the new paragraph. Leave the old paragraph in place. The later one wins.
3. **Put the rule in config** (below), with the reason and the date on the row.
4. **Measure the effect** with a dry run and add the counts to the paragraph.
5. **Do not apply it to data already loaded** unless the owner asks. State what is not yet corrected, per environment.

## The config files

| File | A row says | Typical actions |
|---|---|---|
| `config/exclusions.csv` | records where `field` = `value` are not migrated | `exclude`, `exclude_handover` (not migrated but delivered to the client as a package) |
| `config/value_map.csv` | source value becomes target value in `target_field` | optional second field: `also_field`, `also_value`, `also_rule` (`if_empty`, `if_blank`, `always`) |
| `config/identity_overrides.csv` | this source user or contact is handled in a special way | `map` to a target id, `skip`, `migration_account`, `create_external` |

Rules for the files:

- Match on stable values (ids, exact labels). No names of people.
- Every row has a reason and a date.
- The loader reads the files; it holds no rule of its own. A value with no row holds the record back and lists it as a gap. It does not guess and it does not load blank.
- Extracts keep everything. Exclusions apply at load time, so reconciliation and hand-over packages still work.

## Questions

Keep one numbered list of open questions per audience (business, source administrators, target administrators). For each: the question, the measured size of the problem, a suggested answer, the date asked, the answer. A question with a count and a suggestion gets answered faster.

## Mapping decisions to settle early

- Which system is the master for each kind of record (users, employees, external contacts).
- Which states count as open, and what moves at cutover versus later.
- Audit fields: keep the source's created date and creator, or not.
- Values with no target equivalent; dependent values the target refuses.
- Long text over the target's limit (cut and attach the full text as a file).
- Duplicates in the source against a unique field in the target.
- Files: logos and repeated files, size limits, where a file attaches.
- What is never migrated, and whether the client still needs it as a package.

## Check

After the change, run the tests and a dry run. The record paragraph, the config rows and the dry-run counts must agree.
