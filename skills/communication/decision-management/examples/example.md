# Example: client requests added SMS reminders mid-milestone

**User:** "The client wants SMS reminders too. They said yes in the call."

1. `get_milestone` for `prj_book/mil_reminders` shows scope is email reminders only. `list_change_requests` shows none. This is a scope change, not a clarification.
2. Draft and call `create_change_request`:

```json
{
  "projectId":"prj_book","milestoneId":"mil_reminders","title":"Add SMS reminders to booking notifications",
  "markdown":"## Change\nSend SMS reminders in addition to email.\n\n## Reason\nClient requested SMS after the planning call.\n\n## Impact\n- Requires a paid SMS provider and sender registration.\n- Adds provider integration and delivery-status testing.\n- Current email reminder acceptance criteria stay unchanged.\n\n## Proposed approach\nAdd a follow-up milestone in the next phase after provider credentials are available.\n\n## If declined\nThe project launches with email reminders only.",
  "clientNonce":"sms-cr-20261215-01"
}
```
3. If the result is `executed` with `changeRequestId`, tell the user the request is recorded and still needs a formal decision via the Handoff approval flow. If `approval_required`/`pending`, say it awaits approval.
4. **Do not** add SMS acceptance criteria to the milestone yet. A casual "yes" in chat is not the recorded decision.
5. Only after a person completes the decision and a read shows the request accepted, update scope/docs. If declined, record next steps without modifying scope.

This is the boundary: the agent can draft and raise; the commitment is the person's.
