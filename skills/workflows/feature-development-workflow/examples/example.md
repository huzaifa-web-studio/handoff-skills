# Example — adding CSV export to an existing Handoff project

User request: "We need a CSV export of invoices in the Acme Billing project. Add it to the plan, write the spec and tell me what's needed. The invoice list milestone is already done and accepted, so this is new work."

## 1. Inspect existing state

```json
get_agent_context {}
list_projects { "search": "Acme Billing", "limit": 10 }
```

Result: project `prj_acme`, scopes include `read`, `write`; planning writes automatic.

```json
get_project { "projectId": "prj_acme" }
list_milestones { "projectId": "prj_acme", "status": "all", "pageSize": 50 }
list_milestone_facets { "projectId": "prj_acme" }
list_documents { "projectId": "prj_acme", "search": "invoice", "pageSize": 20 }
list_diagrams { "projectId": "prj_acme", "search": "invoice" }
```

Findings: `mil_list` "Invoice list" is `done`; phases `[1]`; version `v1.0`; one doc `doc_invoice_spec`. Since `mil_list` is accepted, a CSV export is new scope — create a new milestone rather than editing `mil_list`. No change request is needed because we are adding new work, not altering accepted scope.

## 2. Requirements document

```json
create_document {
  "projectId": "prj_acme",
  "title": "Feature spec — Invoice CSV export",
  "kind": "requirement",
  "visibility": "shared",
  "markdown": "# Invoice CSV export\n\n## Outcome\nA workspace member can export the filtered invoice list as CSV.\n\n## Requirements\n1. Export uses the current list filters.\n2. Columns: invoice number, client, issue date, due date, amount, currency, status.\n3. Large results stream or page without timeout.\n\n## Acceptance criteria\n- Export with no filters includes all visible invoices\n- Applying a status filter exports only that status\n- CSV opens correctly in a spreadsheet with UTF-8 characters\n- Amounts keep two decimal places and currency code\n\n## Non-functional\n- Export is permission-checked per workspace\n\n## Out of scope\n- Scheduled exports\n- PDF export\n\n## Open questions\n- Maximum rows per export? Assumption: 50,000 with a clear error above that.",
  "clientNonce": "fd-create-spec-01"
}
```

Result: `{ "status": "executed", "documentId": "doc_csv_spec" }`.

## 3. Design note (simple feature: no diagram fabricated)

```json
create_document {
  "projectId": "prj_acme",
  "title": "Design note — CSV export endpoint",
  "kind": "reference",
  "visibility": "internal",
  "markdown": "## Approach\nAdd `GET /invoices/export.csv` reusing the list query filters.\n\n## Streaming\nStream rows in chunks; cap at 50,000 rows and return 422 above the cap.\n\n## Security\nUse the same workspace authorization as the invoice list; no new environment keys.",
  "clientNonce": "fd-create-design-01"
}
```

Result: `{ "status": "executed", "documentId": "doc_csv_design" }`.

No diagram is created because the change is one endpoint and adds no architecture complexity.

## 4. Create the milestone (phase 2, next release label)

Because phase 1 is the only existing phase and this is new post-acceptance work, the agent first records in its plan message (not a phase entity) that phase 2 means "post-v1 enhancements". One milestone:

```json
create_milestone {
  "projectId": "prj_acme",
  "title": "Invoice CSV export",
  "description": "## Outcome\nMembers can export the filtered invoice list as CSV.\n\n## Context\nSpec: doc_csv_spec. Design: doc_csv_design.\n\n## Definition of done\nExport works from the invoice list with filters and passes acceptance checks.\n\n## Acceptance criteria\n- [ ] Unfiltered export contains all visible invoices\n- [ ] Status filter limits exported rows to that status\n- [ ] UTF-8 and two-decimal amounts render correctly\n- [ ] Above 50,000 rows returns a clear error\n\n## Technical notes\nLikely `src/routes/invoices.ts` and a streaming CSV helper. No new env keys.\n\n## Dependencies\n- Builds on accepted milestone mil_list (invoice list query + authorization).\n- No open blockers.\n\n## Evidence\n- Endpoint test cases for filters, encoding, row cap\n- Manual open of exported file in a spreadsheet",
  "status": "todo",
  "phaseNumber": 2,
  "version": "v1.1",
  "clientNonce": "fd-create-mil-csv-01"
}
```

Result: `{ "status": "executed", "milestoneId": "mil_csv" }`.

Link the shared requirement as primary:

```json
link_document {
  "projectId": "prj_acme",
  "documentId": "doc_csv_spec",
  "milestoneId": "mil_csv",
  "isPrimary": true,
  "clientNonce": "fd-link-spec-csv-01"
}
link_document {
  "projectId": "prj_acme",
  "documentId": "doc_csv_design",
  "milestoneId": "mil_csv",
  "clientNonce": "fd-link-design-csv-01"
}
```

Both return `status: "executed"`.

## 5. Assign only from facts

```json
suggest_assignees {
  "projectId": "prj_acme",
  "skills": ["backend", "typescript"],
  "text": "Invoice CSV export API endpoint",
  "limit": 3
}
```

Expected result shape: `{ "candidates": [{ "userId": "usr_dev1", "score": 82, "reasons": ["skill: typescript", "open milestones: 1"] }] }`. The agent assigns only if the user asked for an owner; here the user did not, so it reports the suggestion and leaves assignment unchanged (no `update_milestone`).

## 6. Implementation notes (recorded from the user, external work)

The user later reports: "Pushed commit `a1b2c3d`, ran `pnpm test invoices` — 14 passed, and opened the CSV in LibreOffice." The agent posts one comment:

```json
create_comment {
  "projectId": "prj_acme",
  "milestoneId": "mil_csv",
  "markdown": "Implementation update (reported from repo run): commit `a1b2c3d` adds `GET /invoices/export.csv`. `pnpm test invoices` reported 14 passed. Manual check: CSV opened in LibreOffice with UTF-8 names and two-decimal amounts intact. Remaining: verify filter edge cases and 50,000-row cap.",
  "clientNonce": "fd-comment-impl-01"
}
```

Result: `{ "status": "executed", "commentId": "cmt_impl" }`. The reply says "reported from repo run"; MCP did not run tests.

## 7. Acceptance evidence and status

```json
get_milestone { "projectId": "prj_acme", "milestoneId": "mil_csv" }
```

Expected shape includes `updatedAt: "2026-12-19T10:00:00.000Z"`, checklist ids `chk_1..chk_4` unchecked, linked docs.

Create the test evidence document:

```json
create_document {
  "projectId": "prj_acme",
  "milestoneId": "mil_csv",
  "title": "Test report — Invoice CSV export",
  "kind": "test",
  "visibility": "internal",
  "markdown": "## Commands\n- `pnpm test invoices` — 14 passed (reported by user)\n\n## Checks\n- Filters: status filter exported matching rows only — observed by user\n- Encoding: UTF-8 client name rendered — observed in LibreOffice\n- Row cap: boundary check pending\n\n## Gaps\n- 50,000 row cap not yet exercised.",
  "clientNonce": "fd-create-test-01"
}
```

Result: `{ "status": "executed", "documentId": "doc_csv_test" }`. Link it:

```json
link_document {
  "projectId": "prj_acme",
  "documentId": "doc_csv_test",
  "milestoneId": "mil_csv",
  "clientNonce": "fd-link-test-csv-01"
}
```

Because one item is pending, status moves to `in_testing`, not `ready`:

```json
update_milestone {
  "projectId": "prj_acme",
  "milestoneId": "mil_csv",
  "status": "in_testing",
  "expectedUpdatedAt": "2026-12-19T10:00:00.000Z",
  "clientNonce": "fd-status-csv-testing-01"
}
```

Expected `{ "status": "executed" }`. Checklist items remain unchecked until the row cap is verified; never tick prematurely. `done` is not set — acceptance is not recorded.

## 8. Verify

```json
get_milestone { "projectId": "prj_acme", "milestoneId": "mil_csv" }
list_milestones { "projectId": "prj_acme", "status": "all", "phaseNumbers": [2] }
list_documents { "projectId": "prj_acme", "search": "CSV", "pageSize": 20 }
get_document { "projectId": "prj_acme", "documentId": "doc_csv_spec" }
```

Reads confirm: `mil_csv` in phase 2, version `v1.1`, status `in_testing`, spec and test docs linked, checklist unchecked. Report ids and the remaining row-cap check.

## 9. Failure branch — stale update and pending comment

Suppose `update_milestone` returns `stale` because a human edited the description after the read:

```json
{ "error": "stale", "expectedUpdatedAt": "2026-12-19T10:00:00.000Z" }
```

Correct behaviour: call `get_milestone` again, read the newer description/checklist, merge only the status change (sending only `status` so the description is untouched), and retry with the new `expectedUpdatedAt` and a fresh `clientNonce`.

If `create_comment` returns `{ "status": "approval_required", "clientNonce": "fd-comment-impl-01" }`, report that the comment awaits approval and do not claim it is posted. Continue with reads only; once approved and confirmed via `list_comments`, report it as live.
