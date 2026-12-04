# ServiceNow: starter notes (check each against your instance)

- **Read:** Table API `/api/now/table/<table>`. Use keyset paging: order by `sys_id`, `sys_id>{last}`, a fixed limit. Avoid `sysparm_offset`.
- **Counts:** Aggregate API `/api/now/stats/<table>` with `sysparm_count=true`. The `X-Total-Count` header on a page is the count before row-level access rules.
- **Short pages:** access rules can remove rows from a page, so a short page does not mean the table is finished. Stop on the count header, not on page length.
- **Unknown fields in a query are ignored without an error.** Check each filter field against the table's columns.
- **Display values:** `sysparm_display_value=all` returns the raw value and the readable value. Keep both.
- **Journal fields** (work notes, comments): the journal table is often not readable by a service account. The full history is in the display value of the field on the parent record. The author is a display name, not an id.
- **Emails:** `sys_email` links to its record by `instance` and `target_table`. Data archiving can move rows to an `ar_` table and re-point their attachments.
- **Attachments:** metadata in `sys_attachment` (`table_name`, `table_sys_id`, `size_bytes`, `hash`), bytes from the Attachment API. Files that arrive with an email can be stored on the parent record. Hidden attachments use a `ZZ_YY` table name prefix.
- **Identity:** `sys_id` is stable and survives a clone for most tables. Check child tables after each refresh.
- **Limits:** honour HTTP 429 `Retry-After`; keep concurrency low; keep `IN` lists under the URL length limit.
- **Dates:** UTC, `yyyy-MM-dd HH:mm:ss`. Display values can be in the user's local time.
- **System actor:** the literal user `system`.
