# Example: duplicate invoice emails reported

**User:** "Customers report duplicate invoice emails. Handle it."

1. `search` `{"q":"duplicate invoice email","types":["milestones","documents","comments"]}` returns nothing; `list_milestones` search "invoice email" shows `mil_invoice_email` in_testing (not done), owned by a member. Reuse related context rather than assuming a new unrelated bug.
2. `get_milestone` shows acceptance criterion "one email per finalized invoice". Evidence supplied by user: two customer reports, provider logs redacted. No reproduction by agent; MCP cannot read logs.
3. Create internal doc "Duplicate invoice emails — investigation" with facts, hypotheses (retry without provider idempotency key most likely; webhook double-send possible), checks not run and impact. `create_document` may return pending approval.
4. If fix is within milestone scope, add/recommend regression acceptance checklist line via `update_milestone` preserving full body and current `expectedUpdatedAt` (scope changes may be gated/locked). If fix requires new email provider work outside agreed scope, call `create_change_request` and leave scope until formally accepted.
5. After external fix, require evidence: regression test for retry path and staging duplicate-send check. Only then create test report, tick criterion with `toggle_checklist`, and move status to ready/in_review as authorized. Comment with outcome, evidence link, remaining risk. Do not claim deployed unless release evidence exists.
