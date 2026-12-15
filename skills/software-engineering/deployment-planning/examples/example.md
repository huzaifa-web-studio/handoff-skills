# Example: runbook for billing version 1.4

**User:** "Write the production deployment runbook for 1.4."

1. `get_project` `{"projectId":"prj_bill"}` shows production URL set (not tested). `list_environments` finds Production; `list_environment_keys` shows `STRIPE_SECRET_KEY` restricted and set, `FEATURE_NEW_INVOICES` set. Values never requested.
2. `get_milestone` and linked test report show staging smoke checks passed (external evidence supplied); rollback has not been rehearsed. The agent has no deployment tools and will not claim to deploy.
3. Create internal reference doc "Billing 1.4 production deployment runbook" via `create_document`:

```markdown
# Billing 1.4 production deployment

## Prerequisites
- Project admin sets/confirms `STRIPE_SECRET_KEY` (restricted) and `FEATURE_NEW_INVOICES` in Handoff Production.
- Database backup verified by [owner role]. Migration adds nullable column only (expand).
- Staging verification: test report [link]. Rollback rehearsal: not performed.

## Deploy
1. [Owner] deploy artifact for version 1.4: exact command/source **TBD — verify with release owner**. Do not run until confirmed.
2. Run migration: expand step only. Expected: column exists nullable; no table lock beyond stated window.
3. Smoke: create test invoice in sandbox-like test tenant; expect 201 and invoice visible.
4. Enable `FEATURE_NEW_INVOICES`; monitor error rate for 30 minutes.

## Rollback
Trigger: smoke failure or error-rate threshold breached (owner defines threshold).
Steps: disable flag first; if schema is backward compatible, no schema rollback required; if not, use forward fix. Full rollback rehearsal: **untested**.
Escalate to release owner role.
```

4. Link the runbook to the deployment milestone; add/confirm acceptance checklist item requiring a completed post-deploy report. Report the runbook as a plan; if asked to deploy, explain MCP cannot deploy. Later record actual supplied evidence with source and time, not invented command output.
