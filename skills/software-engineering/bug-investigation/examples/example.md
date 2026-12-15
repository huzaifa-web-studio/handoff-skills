# Example: intermittent duplicate order emails

**User:** "Some customers get duplicate order confirmation emails. Sentry shows it happens on retries. Investigate."

1. `list_milestones` search "email" and `get_milestone` for the order-notifications milestone; `list_comments` notes a provider timeout issue. No bug report doc exists.
2. Evidence supplied: two provider timeout logs and duplicate sends. The agent does not have log/repo tools; it relies on supplied sanitized excerpts.
3. Hypotheses: (a) queue retry re-runs send after provider accepted first request; (b) webhook triggers second send; (c) duplicate job enqueue. Discriminating checks: compare provider idempotency keys/message ids across duplicates; inspect enqueue records. Mark checks requiring repo/log access as not run.
4. User provides provider message IDs showing same key missing. Cause probable (not fully confirmed): retry path lacks idempotency key.
5. Recommend fix: derive deterministic provider idempotency key from order+template; add retry integration test; verify duplicate rate and provider response.
6. Create internal doc "Duplicate order emails investigation" via `create_document` with facts vs hypotheses and evidence gaps. Link to a bug-fix milestone if one exists or propose a checklist criterion for regression verification; do not claim the fix is implemented or verified.
