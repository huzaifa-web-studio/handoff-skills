# Environment variable record

Use this structure for a declaration or audit report. It contains metadata only — never values.

## Request

- **Project:** <project name> (`prj_...`)
- **Environment:** <environment name> (`env_...`)
- **Trigger:** <why the keys are needed now / what is blocked>
- **Read at:** <time or "fresh read">

## Key status

| Key | Status | Restricted | Value | Action | Note |
| --- | --- | --- | --- | --- | --- |
| `DATABASE_URL` | existing | yes | Set | none | Note is clear |
| `RESEND_API_KEY` | missing | yes | Not set | Declared; person sets value in app | Dashboard path, format, owner recorded |
| `SITE_URL` | existing | no | Not set | Person sets value in app | Public configuration |

Status values: `existing` or `missing`. Value values: `Set` or `Not set` only.

## Writes performed

| Tool | Target | Key | `restricted` | `clientNonce` | Result |
| --- | --- | --- | --- | --- | --- |
| `create_environment_variable` | Staging (`env_...`) | `RESEND_API_KEY` | true | `envvar-stg-resend-01` | executed / pending / throttled |

Copy the tool result status literally. Only `executed` counts as created.

## Note written

```text
What it is and what it is used for. Get it at <dashboard path or command>.
Format: <safe prefix or shape>. Owner: <person>. <Per-environment or shared>.
```

## Validation

- Re-read with `list_environment_keys` and confirm the row exists.
- Confirm `restricted` matches the table above.
- Confirm value status is `Not set` unless a person has since set it.
- Confirm no duplicate rows exist from a retry.

## Person action required

- Set the value for `RESEND_API_KEY` on Staging in the Handoff app.
- Do not paste the value into chat, comments, documents or notes.
- If a milestone is blocked, name it and the exact `statusNote` used.

## Open gaps

- <Existing key whose note or `restricted` flag needs an admin to fix in the app, or "None".>
- <Any key not yet declared because the environment itself is missing.>
