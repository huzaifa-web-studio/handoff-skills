# Example: review a refund endpoint diff

**User:** "Review this patch for the refund endpoint. Here is the diff and test output."

1. The diff is supplied, including tests that pass externally. The agent reads it; no repository tool is needed or claimed.
2. Finding 1 — **Blocker:** `src/refunds.ts` handler trusts `amount` from the request without checking it is ≤ remaining order total. Scenario: partial refunds can exceed captured amount. Fix: validate against remaining balance inside transaction.
3. Finding 2 — **Should-fix:** idempotency key is checked before insert but not unique-constrained; concurrent retries can double-refund. Add DB uniqueness/conflict handling.
4. Finding 3 — **Question:** tests mock the payment provider success path only; what happens on timeout after provider charge? Ask for retry/cancel semantics.
5. The user wants a record: create internal reference doc via `create_document` "Refund endpoint review" with findings and link to milestone; or post concise summary with `create_comment`. Do not paste internal exploit details into a shared client doc without approval.
6. State that fixes and CI reruns happen outside Handoff and were not performed.
