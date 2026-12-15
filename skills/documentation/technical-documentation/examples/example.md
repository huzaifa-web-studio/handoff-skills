# Example: password reset setup guide

**Request:** "Document how a new developer runs the billing service locally."

1. `list_documents` with `{"projectId":"prj_bill","search":"setup"}` returns nothing relevant.
2. `list_environment_keys` for Development returns `DATABASE_URL`, `REDIS_URL`, `SESSION_SECRET`; none have values exposed.
3. Create an internal reference doc with `create_document`:

```json
{
  "projectId": "prj_bill",
  "title": "Billing service local setup",
  "kind": "reference",
  "visibility": "internal",
  "markdown": "# Billing service local setup\n\n## Prerequisites\n- Node.js 22\n- Docker\n\n## Configure\nAsk an admin to set `$DATABASE_URL`, `$REDIS_URL` and `$SESSION_SECRET` in the Development environment of Handoff. Values are never copied into this document.\n\n## Run\n```bash\ndocker compose up -d db redis\nnpm install\nnpm run dev\n```\n\n## Verify\nOpen `/health`; expected status 200 and database `ok`.\n\n## Troubleshooting\n- Connection refused: confirm containers are healthy.\n\n## Not verified\nCommands were taken from package scripts and not executed during authoring.",
  "clientNonce": "billing-setup-20261215-01"
}
```
4. On `executed`, call `get_document` with the returned `documentId` and confirm headings, inline code and fenced code survived.
5. Tell the user the guide is internal and which environment keys a person must set.

If content write returns `approval_required`, report it as awaiting approval and do not say the guide exists.
