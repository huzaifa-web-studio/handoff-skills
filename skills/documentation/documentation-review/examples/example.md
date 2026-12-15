# Example: review a setup guide before client sharing

**User:** "Review the setup guide before we mark it shared."

1. `list_documents` → `doc_setup` title suggests internal environment details. `get_document` reads the body and finds an example connection string that looks like a live credential, plus a command with no verification step.
2. `get_milestone` for the linked milestone shows the guide is referenced but no test evidence exists.
3. Findings (no edits):

- **Blocker** — Configure: a literal credential appears. Remove it; reference the environment key only, and rotate the exposed credential in the external system.
- **Blocker** — Visibility: document contains internal infrastructure hostnames not suitable for shared access.
- **Should-fix** — Verify: no expected result or troubleshooting step.
- **Unverified** — No evidence the commands were run; label as unverified or arrange a test.

4. Recommend keeping `internal` until blockers are fixed. Offer to apply changes with `update_document` only after confirmation, using `expectedUpdatedAt`.

The agent does not change visibility or paste the suspected secret into its report.
