# Example: choose a queue for notification delivery

**User:** "Our API sends emails inline and times out. Help us choose between a managed queue and a database outbox."

1. Read `get_project`, architecture doc and notification milestone via get_milestone/list_documents. Drivers: request latency under load, delivery retries, no additional on-call burden, team already knows Postgres, timeline. Unknown: monthly budget ceiling and volume forecast — state as open questions.
2. Compare:
   - Managed queue (for example cloud pub/sub): strong retries/scaling; new provider, cost, IAM/ops learning. Reversible; fastest operationally if budget allows.
   - DB outbox + worker: uses existing DB/transactions; operational load on team, polling/locking concerns, harder at high scale. Reversible with migration.
   - Inline send: fails latency/timeouts; only acceptable short-term. Do not recommend.
3. Recommend managed queue if budget allows; otherwise DB outbox with defined volume ceiling. This is a decision with unknown budget, so record status **proposed** and ask the decision owner.
4. Create internal reference doc "Notification delivery queue decision" via `create_document` with options and open question. If the owner later confirms, update with `expectedUpdatedAt` to accepted, date/owner, and follow-up milestone for implementation. If managed queue adds unplanned vendor cost/scope, create a change request via `create_change_request` and don't update scope until the formal decision result is executed.
5. Communicate rationale via milestone comment to affected people; create checklist criteria (retry, idempotency, monitoring). Verify docs/milestones via reads.
