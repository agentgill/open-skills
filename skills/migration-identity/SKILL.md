---
name: migration-identity
description: Resolve the people and owners that migrated records point at (users, agents, employees, external contacts, queues) before any data loads. Use when building a user or contact map, when records are held because a person does not resolve, when deciding how to match people between two systems, or before the first load in a new environment.
---

# Identities before data

Goal: every reference to a person or owner in the records to load resolves to exactly one record in the target, by a rule the business agreed. Run this before the first load in every environment, because the people differ between environments.

## Principles

- **One master per kind of person.** Agree which system is the master for active users, former users, employees and external contacts. The migration matches to the master's records; it creates only what it is the master for.
- **Match on one agreed key.** Prefer a stable business key (staff number, external id). Other evidence (email, name) can suggest a match for review; it does not decide alone unless the business agrees.
- **Never create an active user.** A source user with no match is created inactive, or mapped to the migration account.
- **No record without its person.** If a mandatory person does not resolve, the record is held back and listed. It is not loaded with a blank.
- **Scope by reference.** Create and match only the people that the records in scope name.

## Steps

1. **Collect references.** From the extract, list every user and contact the in-scope records name: reference fields, creator and updater logins, authors inside text histories. Count how often each is used.
2. **Read the target's people** (read-only) with the keys you match on.
3. **Build the map:** for each source person: `matched`, `create`, `ambiguous` (key shared by several records), `no_key`, `not_found`. Write it under `data/`, and a count by status.
4. **Apply overrides** from `config/identity_overrides.csv` (decided through `migration-decisions`). An override wins over a match, so review old override rows when the data improves.
5. **The gate.** One command that exits 0 only when every required reference resolves. Loads do not start until it passes. Loaders take target ids from the gate's output and never match on their own.
6. **Create what is missing** with the load protocol (`migration-load`): inactive users, external contacts.
7. **Stamp the source id** on the matched target records where the key is unique, so later loads match by id.
8. **Re-run the map** after each source refresh and for each target environment.

## Cases that always appear

- **The platform's own actor** (for example `system`): map it to the migration account.
- **A key shared by several source records** (the same person entered twice): the unique id field in the target can hold one value. Match by the key, do not stamp.
- **A person with no key:** decide per group (create as external, name a person per record, leave the record out).
- **A key that the target does not have yet:** the master may add the person later. A placeholder created now can become a duplicate; agree who cleans it up, and make the placeholder easy to find.
- **Test accounts in the target** that carry real addresses: exclude them from matching by email.
- **Display names as authors:** resolve only when exactly one user has that name.
- **Hidden users:** if the source hides users from the account, references to them look deleted. Check again after the administrators change access.
- **Visibility in the target:** a record the live integration cannot see can still block it (duplicate rules). Set the owner the integration expects.

## Output and record

Counts by status in the chat; the lists with personal data only in review files (`migration-review-files`). Record the gate result and the counts in `AGENTS.md`.
