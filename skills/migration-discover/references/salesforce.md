# Salesforce: starter notes (check each against your org)

- **Access:** the `sf` CLI with one alias per org and per account. Use a dedicated migration user for writes, so migrated records are distinct from user and integration records.
- **Describe as the migration user:** `createable` and `updateable` per field differ by user and by org. Check them before each load in a new org.
- **Re-run key:** a unique external id field per object that holds the source record id. A unique field also refuses duplicate source values, so check the source for duplicates first.
- **Audit fields:** `CreatedDate` and `CreatedById` can be set only at insert and only with the permission "Set Audit Fields upon Record Creation". They cannot be corrected later.
- **Automation:** validation rules, flows and triggers fire on bulk loads. Use a bypass permission for the migration user and confirm from the org that the user holds it.
- **Picklists:** restricted and dependent picklists refuse a value that is not offered under its controlling value. Map values in config, and test combinations in a dry run.
- **Bulk API 2.0:** state the column delimiter and line ending explicitly. A command that is interrupted may already have submitted its job: list the ingest jobs and count the records before you report.
- **Not supported by Bulk API 2.0:** some objects (for example classic Attachment). Use the REST collections API.
- **Owners:** an inactive user can own records only with the matching permission; some objects refuse an inactive owner.
- **Emails:** inserting an email on a case can create activity records and can set external visibility. Read back and correct in a follow-up update.
- **Files:** `ContentVersion` and `ContentDocumentLink`. A file created for another user can be invisible to the loader without "Query All Files". A link to a sent email is refused; classic attachments work there.
- **Notes:** enhanced notes are files; the owner must equal the creator.
- **Sandboxes:** mask email addresses, check email deliverability, check default picklist values (for example country), check file storage.
- **Deletes:** records go to the recycle bin for a limited time. Children can block or cascade.
- **Sharing:** an integration user without "View All" sees only the records it owns. Records it cannot see can still block it through duplicate rules.
