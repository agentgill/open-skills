# Workday: starter notes (check each against your tenant)

Workday is usually the **master for workers**. In a migration it is more often a reference source (who is an employee, who has left) than the system whose history is moved.

- **How data arrives:** often as a report file (custom report, integration output) from the Workday team, not through an API call you make. Record the report name, the date and the row count of every file. A new file replaces the old one: compare them (rows added, removed, changed).
- **Keys:** the Workday ID (WID) is the stable key. Employee ID and other numbers can be reused or differ between systems. One person can have several worker records (one per engagement).
- **Live integration:** if an integration already feeds the target, it is the master for those records. Do not update records it owns without agreement, and load new records in the form the integration writes (same spelling, same key), so the integration finds them later.
- **File quality checks before a load:** text encoding (repair mis-decoded text), invisible characters (zero-width and no-break spaces), capitalisation that differs from the live feed, blank mandatory values, the same key on two rows, values longer than the target field.
- **Classify before you load:** new and clean; already in the target by key; key conflict with another record; duplicate inside the file; not in the expected state. Load only the first group; list the others with the reason for a decision.
- **Managers and other self-references:** set them in a second pass, after all the records exist.
- **Email addresses:** mask them in test environments; load real ones in production only.
