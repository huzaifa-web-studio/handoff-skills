# Example: posting a release delay update

**User:** "Tell the Acme channel the release moved to Thursday because of the payment test failure."

1. `search` with `{"q":"Acme","types":["channels"]}` returns channel conversation `conv_acme`.
2. `get_thread` `{"conversationId":"conv_acme","limit":20}` shows the previous release update root `msg_prev`. If replying there, use its id as `parentId`.
3. `send_message`:

```json
{
  "conversationId":"conv_acme",
  "parentId":"msg_prev",
  "markdown":"The release moves to **Thursday**. The payment smoke test is failing, and we are fixing it before go-live. Next update: Wednesday 15:00. Track it in milestone `PAY-14`.",
  "clientNonce":"acme-delay-20261215-01"
}
```
4. If executed, the update is sent. If `approval_required` or `pending`, tell the user it needs approval and do not say the channel was notified. If `throttled`, wait `retryAfterMs` and retry same nonce.

Do not claim the client acknowledged it; no read receipt is implied.
