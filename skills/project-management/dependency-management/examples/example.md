# Example: checkout UI depends on the payment API contract

**User:** "The checkout UI milestone is waiting on payments. Record that and tell me what's really on the critical path."

1. `list_milestones` status all → `mil_ui` (todo), `mil_pay_api` (in_development), `mil_pay_db` (done), `mil_release` (todo). `get_milestone` reads descriptions and statuses. No dependency is recorded.
2. Analysis: `mil_ui` needs the API contract v2 accepted from `mil_pay_api`; `mil_release` needs UI and API verification. `mil_pay_api` itself depends on the accepted data model in `mil_pay_db` (done). Critical chain: pay API → checkout UI → release. No cycle.
3. Update `mil_ui` with full merged description including:
```markdown
## Dependencies
- `mil_pay_api` — API contract v2 accepted and versioned. Owner: payment API assignee. Evidence: decision record link. Impact: UI field mapping cannot freeze until accepted.
- Fallback: build against draft contract behind a feature flag; do not mark integration complete until accepted.
```
Call `update_milestone` with the complete body, `expectedUpdatedAt` from the latest `get_milestone`, and a nonce.
4. Verify via `get_milestone`. If the UI milestone were actively blocked, set `status:"blocked"` with a factual `statusNote`; otherwise leave its current status and note the dependency.

This dependency is now explicit text, not a structured relation the board will enforce.
