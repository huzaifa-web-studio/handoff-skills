# Example: declaring email and site keys on Staging

## User request

> The booking confirmation milestone needs email working on Staging. We also need the public site URL there. I think the email key is missing.

## Preflight reads

The session is already in project `prj_bookings` ("Barber Shop Booking"). The agent is unsure whether writes are allowed, so it starts with context, then reads environments and existing keys.

```json
// get_agent_context
{}
```

Expected result shape: person, workspace, granted scopes including `read` and `write`, approval mode (`planning: auto`, `content: approval`), daily budget usage.

```json
// list_environments
{ "projectId": "prj_bookings" }
```

Expected result shape:

```json
{
  "environments": [
    { "id": "env_dev", "name": "Development", "variableCount": 2, "position": 0 },
    { "id": "env_stg", "name": "Staging", "variableCount": 1, "position": 1 },
    { "id": "env_prd", "name": "Production", "variableCount": 1, "position": 2 }
  ]
}
```

```json
// list_environment_keys
{ "projectId": "prj_bookings", "environmentId": "env_stg", "limit": 50 }
```

Expected result shape:

```json
{
  "keys": [
    {
      "key": "DATABASE_URL",
      "note": "Preview D1 database connection string. Owner: Sam. Differs per environment.",
      "restricted": true,
      "set": true
    }
  ]
}
```

The agent confirms `RESEND_API_KEY` and `SITE_URL` are absent on Staging. It has not seen and cannot see either value.

## Creating the two keys

Two logical actions, two distinct nonces.

```json
// create_environment_variable
{
  "projectId": "prj_bookings",
  "environmentId": "env_stg",
  "key": "RESEND_API_KEY",
  "note": "Resend API key used to send booking confirmation emails from Staging. Get it at Resend dashboard > API Keys > Create API Key with sending-only permission. Format: starts with re_. A test key is fine for Staging; Production needs a live key. Owner: Maya Chen.",
  "restricted": true,
  "clientNonce": "envvar-stg-resend-01"
}
```

Expected result:

```json
{
  "status": "executed",
  "key": "RESEND_API_KEY",
  "environmentId": "env_stg",
  "restricted": true,
  "valueSet": false
}
```

```json
// create_environment_variable
{
  "projectId": "prj_bookings",
  "environmentId": "env_stg",
  "key": "SITE_URL",
  "note": "Public base URL of the Staging site, used for links in confirmation emails. Copy the Staging URL from the project links. Format: https://<staging-host>. Same key name exists in Production with a different value. Owner: Sam.",
  "restricted": false,
  "clientNonce": "envvar-stg-siteurl-01"
}
```

Expected result:

```json
{
  "status": "executed",
  "key": "SITE_URL",
  "environmentId": "env_stg",
  "restricted": false,
  "valueSet": false
}
```

## Validation read

```json
// list_environment_keys
{ "projectId": "prj_bookings", "environmentId": "env_stg", "search": "RESEND_API_KEY" }
```

Expected: one row, `restricted: true`, value not set. A second read with `"search": "SITE_URL"` shows one row, `restricted: false`, value not set. Re-reading with an empty search confirms no duplicates.

## Final message and single comment

The agent tells the user:

- `RESEND_API_KEY` (restricted) and `SITE_URL` (not restricted) are declared on Staging.
- Both show **Not set**. Maya owns the Resend key; set both values in the Handoff app, not in chat.

Because the milestone is blocked on email, the agent leaves one comment on `mil_booking_confirm` and sets the milestone blocked:

```json
// create_comment
{
  "projectId": "prj_bookings",
  "milestoneId": "mil_booking_confirm",
  "markdown": "**Staging keys needed to finish email confirmation**\n\n- `$RESEND_API_KEY` — set by @[Maya Chen](user_maya). Resend dashboard > API Keys, sending-only. A test key is fine on Staging.\n- `$SITE_URL` — set by @[Sam Ortiz](user_sam). Public Staging URL.\n\nBoth key names are declared on Staging and show **Not set**. Set the values in the Handoff app; do not paste them here.",
  "clientNonce": "comment-stg-keys-01"
}
```

Expected result: `status: "executed"`. If it returns `pending` or `approval_required`, the comment is not posted yet; the agent reports that it awaits approval rather than claiming it is live.

```json
// update_milestone
{
  "projectId": "prj_bookings",
  "milestoneId": "mil_booking_confirm",
  "status": "blocked",
  "statusNote": "Waiting for RESEND_API_KEY and SITE_URL values to be set on Staging (keys declared, values not set).",
  "expectedUpdatedAt": "2026-12-15T10:20:00.000Z",
  "clientNonce": "mil-block-stg-keys-01"
}
```

## Failure branch

Suppose the first `create_environment_variable` call returns:

```json
{
  "status": "executed",
  "key": "RESEND_API_KEY",
  "environmentId": "env_stg",
  "restricted": true,
  "valueSet": false
}
```

but the second returns:

```json
{
  "throttled": true,
  "reason": "rate",
  "retryAfterMs": 15000,
  "remaining": 0,
  "hint": "Wait 15s before the next write."
}
```

The agent waits 15 seconds, then retries `SITE_URL` with the **same** nonce `envvar-stg-siteurl-01`. It does not create a new nonce or tell the user both keys exist until the retry reports `executed`. If the retry returns `pending` or `approval_required`, it reports `SITE_URL` as awaiting approval, validates only what exists, and does not set the milestone blocked note to claim both keys are declared.
