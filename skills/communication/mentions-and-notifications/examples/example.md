# Example: notify the reviewer on a milestone comment

**User:** "Ask Priya to review the checkout test report."

1. `list_members` with `{"search":"Priya"}` returns one member `{"id":"usr_priya","displayName":"Priya N."}`.
2. `get_project` confirms membership; `get_milestone` shows reviewer work is relevant. `list_comments` confirms no existing request.
3. `create_comment`:

```json
{
  "projectId":"prj_shop","milestoneId":"mil_checkout",
  "markdown":"@[Priya N.](user:usr_priya) please review the linked test report before we mark acceptance. Focus on the failed refund case and confirm whether it is in scope.",
  "clientNonce":"priya-review-20261215-01"
}
```
4. If executed, the comment is posted and the normal mention notification applies on the app side. Do not claim Priya has read or accepted it.
5. If pending approval, report that the mention has not been sent yet.

For notifications: `list_notifications` `{"limit":20}` may return an unread mention linking to the milestone. Report the list and say marking read requires the app.
