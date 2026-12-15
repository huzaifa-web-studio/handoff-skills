# Example: a setup guide with safe formatting

**User:** "Write the local setup guide for Accounts Portal and mention the database variable."

1. `get_agent_context` confirms `write`; `list_projects` with `{"search":"Accounts Portal"}` returns `prj_acc`.
2. `list_environment_keys` for the Development environment returns key `DATABASE_URL`; its value is never returned.
3. `list_members` with `{"search":"Sam"}` returns `{"id":"usr_sam"}`. No id is guessed.
4. Create the internal document:

```json
{
  "projectId": "prj_acc",
  "title": "Local development setup",
  "kind": "reference",
  "visibility": "internal",
  "markdown": "# Local setup\n\n## Prerequisites\n- Node.js 22\n\n## Configure\nCopy `.env.example` and ask an admin to set `$DATABASE_URL` in Handoff.\n\n| Variable | Purpose |\n|---|---|\n| `DATABASE_URL` | PostgreSQL connection |\n\n```bash\nnpm install\nnpm run dev\n```\n\nQuestions: @[Sam](user:usr_sam)",
  "clientNonce": "setup-doc-20261215-01"
}
```
5. If the result says `executed` with `documentId`, call `get_document` and check the heading, table, code block and mention. If it says `approval_required`, report it as awaiting approval and do not create a second copy.
6. If `upload_attachment` was needed for a screenshot, embed it as `![Local app](<returned-url>)` on its own line only after upload completion.

**Never:** include the database URL itself, paste an API key, or claim a pending document exists.
