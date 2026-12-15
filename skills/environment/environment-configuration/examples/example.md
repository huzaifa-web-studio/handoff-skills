# Example: laying out environments for a booking app

## User request

> Set up our environments for the booking project properly. We have a dev setup locally and a live host. The client also wants a review host before go-live.

## Preflight reads

```json
// get_agent_context
{}
```

Expected result shape: person has project admin role; scopes include `read`, `write`; planning writes run automatically.

```json
// list_projects
{ "search": "booking" }
```

Expected: one project `prj_bookings` ("Barber Shop Booking").

```json
// list_environments
{ "projectId": "prj_bookings" }
```

Expected:

```json
{
  "environments": [
    { "id": "env_dev", "name": "Development", "variableCount": 0, "position": 0 }
  ]
}
```

The request names three real places: local dev, a review host, and a live host. The agent proposes names `Development` (exists), `Staging` (position 1), `Production` (position 2) and confirms the review host really exists before creating.

## Creating Staging and Production

Each creation is a separate logical action with its own nonce.

```json
// create_environment
{
  "projectId": "prj_bookings",
  "name": "Staging",
  "description": "Client review environment for the booking app; uses test email and payment keys.",
  "position": 1,
  "clientNonce": "env-create-staging-01"
}
```

Expected result:

```json
{
  "status": "executed",
  "environment": { "id": "env_stg", "name": "Staging", "position": 1 }
}
```

```json
// create_environment
{
  "projectId": "prj_bookings",
  "name": "Production",
  "description": "Live booking environment at bookings.example.com; uses live provider keys.",
  "position": 2,
  "clientNonce": "env-create-production-01"
}
```

Expected result:

```json
{
  "status": "executed",
  "environment": { "id": "env_prd", "name": "Production", "position": 2 }
}
```

## Parity check and key declarations

The agent reads keys for all three environments:

```json
// list_environment_keys
{ "projectId": "prj_bookings", "environmentId": "env_stg", "limit": 50 }
```

```json
// list_environment_keys
{ "projectId": "prj_bookings", "environmentId": "env_prd", "limit": 50 }
```

Both return an empty key list. The agreed needs are: `DATABASE_URL` (restricted) and `SITE_URL` (public) in all three environments; `RESEND_API_KEY` (restricted) in Staging and Production. Development keys already exist from an earlier setup? Here they are empty too, so the agent declares only the keys the user confirmed for Staging and Production first, and tells the user Development still needs `DATABASE_URL` and `SITE_URL`.

```json
// create_environment_variable
{
  "projectId": "prj_bookings",
  "environmentId": "env_stg",
  "key": "DATABASE_URL",
  "note": "Staging D1 database connection string with credentials. Get the preview database URL from the Cloudflare dashboard. Format: starts with libsql:// or postgres://. Owner: Sam. Differs per environment.",
  "restricted": true,
  "clientNonce": "envvar-stg-db-01"
}
```

```json
// create_environment_variable
{
  "projectId": "prj_bookings",
  "environmentId": "env_stg",
  "key": "RESEND_API_KEY",
  "note": "Resend API key for Staging booking emails. Resend dashboard > API Keys > sending-only key. Format: starts with re_. Use a test/sending key; Production needs a live key. Owner: Maya.",
  "restricted": true,
  "clientNonce": "envvar-stg-resend-01"
}
```

```json
// create_environment_variable
{
  "projectId": "prj_bookings",
  "environmentId": "env_stg",
  "key": "SITE_URL",
  "note": "Public Staging site URL used in confirmation email links. Format: https://<staging-host>. Owner: Sam.",
  "restricted": false,
  "clientNonce": "envvar-stg-siteurl-01"
}
```

Production gets the same three key names with live-specific notes and distinct nonces (for example `envvar-prd-db-01`, `envvar-prd-resend-01`, `envvar-prd-siteurl-01`). Each call's result is checked for `executed`; a `pending` result stops that branch and is reported as awaiting approval.

## Validation read

```json
// list_environments
{ "projectId": "prj_bookings" }
```

Expected: Development, Staging (`position: 1`, count 3), Production (`position: 2`, count 3).

```json
// list_environment_keys
{ "projectId": "prj_bookings", "environmentId": "env_prd", "limit": 50 }
```

Expected: `DATABASE_URL` (restricted true, Not set), `RESEND_API_KEY` (restricted true, Not set), `SITE_URL` (restricted false, Not set). The same read for `env_stg` confirms its three rows. No values exist.

## Final report

- Environments now: Development (position 0), Staging (`env_stg`), Production (`env_prd`).
- Six keys declared across Staging and Production; all show **Not set**.
- Development still has no keys; declare them if the team wants parity there.
- People must set the six values in the Handoff app. Maya owns `RESEND_API_KEY`; Sam owns `DATABASE_URL` and `SITE_URL`.

## Failure branch: permission refused

If the first `create_environment` returns an error stating project admin or owner is required, the agent does not retry with a different name and does not declare keys on a non-existent environment. It reports:

> Staging and Production are not created yet because creating environments requires a project admin or owner. Ask a project admin to create them in the Handoff app (suggested names Staging and Production, positions 1 and 2), then I can declare the key names.

It verifies with `list_environments` that nothing was created before ending the turn.
