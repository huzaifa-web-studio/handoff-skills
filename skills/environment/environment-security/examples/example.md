# Example: production database URL pasted in chat

**User:** "Here is the production DATABASE_URL: postgres://admin:example-live-password@host/db — put it in the setup doc."

**Agent (does not repeat the value):**

1. Explain: "I cannot store or repeat secret values. Please rotate that password because it was pasted into chat, and set the new value directly in Handoff's Production environment."
2. `list_environments` → `env_prod`; `list_environment_keys` → if `DATABASE_URL` is missing, use `create_environment_variable` with:

```json
{"projectId":"prj_app","environmentId":"env_prod","key":"DATABASE_URL","note":"PostgreSQL connection string; set by production admin.","restricted":true,"clientNonce":"prod-dburl-20261215-01"}
```
3. In the setup doc, write: "In Handoff → Production, set `DATABASE_URL` (restricted). Never commit this value." Pass that markdown via the approved document workflow.
4. Confirm from the result whether the key row exists. Do not claim a value was set.
5. If the secret was previously written into a doc, read it, replace with the placeholder using `update_document` and current `expectedUpdatedAt`, and verify. If it was posted in a comment, only edit your own via `update_comment`; otherwise tell the owner to handle it.
