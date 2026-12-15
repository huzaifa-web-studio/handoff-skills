# Example: documenting environments for handover

**User:** "Write an env handover doc for the billing project."

1. `list_environments` `{"projectId":"prj_bill"}` returns Development `env_dev`, Staging `env_stg`, Production `env_prod`.
2. For each, call `list_environment_keys` (never a value tool exists). Results show `DATABASE_URL`, `REDIS_URL` set; `STRIPE_SECRET_KEY` set and restricted in Staging/Production; `FEATURE_BILLING_V2` unset in Development.
3. `list_documents` search "environment" shows no existing guide. Create internal reference doc via `create_document`:

```json
{
  "projectId":"prj_bill","title":"Environment configuration handover","kind":"reference","visibility":"internal",
  "markdown":"# Environment configuration\n\nValues are set only in Handoff.\n\n| Key | Development | Staging | Production | Restricted | Purpose |\n|---|---|---|---|---|---|\n| `DATABASE_URL` | set | set | set | no | PostgreSQL connection |\n| `STRIPE_SECRET_KEY` | not required | set | set | yes | Billing provider secret |\n| `FEATURE_BILLING_V2` | not set | set | set | no | Enable new invoice flow |\n\nUse placeholders such as `DATABASE_URL=<set-in-handoff>` in local examples. Ask a project admin to set restricted values. If a secret is exposed, rotate it with the provider first.",
  "clientNonce":"billing-env-doc-20261215-01"
}
```
4. If executed, read back with `get_document` and confirm no value-shaped strings. Report unset keys as a follow-up for a person, not something you set.
