# System profile: <system> (<role: source | target | master for X>)

Filled by the `migration-discover` skill. Every line is a fact checked against the system or its documentation, with the date. Write "not checked" where it is not.

## Access
- Base URL per environment (configuration, never hard-coded):
- Authentication method, account, and where the credentials come from:
- Roles or permissions the account needs, and what it cannot see:

## Read
- API or export used per object:
- Paging method that is safe for a full read (keyset, cursor, bulk job), and the method to avoid:
- Page size, rate limits, concurrency limit, retry rule:
- How to get an independent count of the rows that match a query:
- Behaviour on an unknown field or filter (error, or silently ignored):
- Rows or fields hidden by access rules, and how that shows:
- Archived, soft-deleted or history tables that hold part of the data:
- Files and attachments: how listed, how downloaded, size and hash available:
- Date and time format and time zone:
- Stable record id, and whether it survives a refresh or clone:

## Write (target systems)
- Bulk and single-record APIs, limits, batch sizes:
- Field for the source record id (the re-run key), and whether it is unique:
- Audit fields (created date, created by): can they be set, by which permission, only at create?
- Automation that fires on insert (rules, flows, triggers, emails) and how the migration account skips it:
- Required fields, restricted and dependent picklists, field length limits:
- Ownership rules (inactive owners, queues), sharing and visibility defaults:
- File storage limits and how to read them:
- Delete behaviour (recycle bin, cascade, who may delete):
- How a submitted bulk job is listed and checked after an interrupted command:

## Differences between environments
<Settings and permissions that differ between test, UAT and production. Check them from the system before each load.>

## Open questions for the system administrators
<Numbered, with the date asked and the answer.>
