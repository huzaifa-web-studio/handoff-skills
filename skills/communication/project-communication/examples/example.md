# Example: weekly client update

**User:** "Send the client a weekly update for the booking site."

1. `get_agent_context`; `get_milestone_board` with `{"projectId":"prj_book","columnLimit":50}` shows done: Booking form, Calendar sync; in_testing: Payments; blocked: SMS reminders (vendor key missing).
2. `get_milestone` for Payments and SMS reminders, `list_documents` for accepted test reports. Only facts with evidence are included; no internal estimate is shown.
3. `search` channels → `conv_client`. `get_thread` reads prior weekly update to continue in thread.
4. `send_message`:

```json
{"conversationId":"conv_client","markdown":"**Weekly update — booking site**\n\n- **Ready:** booking form and calendar sync.\n- **In testing:** payments; verification report is in progress.\n- **Needs your action:** SMS reminders are blocked until the provider account is connected. Please have an admin set the provider credentials in Handoff.\n- **Next:** finish payment verification and retest SMS once credentials are set.","clientNonce":"book-weekly-20261215-01"}
```
5. If executed, report sent. If pending approval, report awaiting. Avoid sending the same content as a milestone comment; reference it if needed.
