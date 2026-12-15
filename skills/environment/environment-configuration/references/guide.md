# Environment configuration — detailed guide

## What an environment is in Handoff

An environment is a named container of variable keys attached to one project. Common names are Development, Staging and Production. The environment holds key names, notes and set status; values are entered by people in the app and are never returned by MCP.

Verified tool surface:

- `list_environments({ projectId })` — ids, names, variable counts.
- `list_environment_keys({ projectId, environmentId, search?, limit? })` — keys, notes, `restricted`, set status.
- `create_environment({ projectId, name, description?, position?, clientNonce })` — admin/owner only.
- `create_environment_variable({ projectId, environmentId, key, note?, restricted?, clientNonce })` — declares a key with no value.

Not available: update or rename an environment, reorder an environment after creation, delete an environment, delete a variable, reveal or set a value.

## Sizing the environment set

Ask: where does this code actually run, and does the client see it? Environment count should mirror real deployment targets.

| Reality | Environments to create |
| --- | --- |
| Static marketing site, production host with automatic previews | Production |
| Web app with local development and one live host | Development, Production |
| App with a separate client review/preview host | Development, Staging, Production |
| Payments, email sending or auth with test vs live modes | Development, Staging, Production (test values in Dev/Staging, live only in Production) |

When the team already uses a different naming convention that is clear and stable, follow it. Avoid cute or ambiguous names, environment names embedded in keys, and duplicates like `Prod` plus `Production` unless the team truly has two production-like places.

## `create_environment` details

| Field | Rule |
| --- | --- |
| `projectId` | Required, string 1–64, from `list_projects` |
| `name` | Required, 1–80 characters |
| `description` | Optional, ≤ 500 characters; say what the environment is for and where it runs |
| `position` | Optional integer 0–99; ascending UI order |
| `clientNonce` | Required, 8–64 chars `[A-Za-z0-9_-]`, unique per create |

The creator is not asked for keys at creation; the environment starts empty. Project admins and owners are the only roles allowed. A strict planning mode or connection policy may require approval; handle results literally:

- `executed` — environment exists.
- `pending` / `approval_required` — not created; tell the person and wait for approval.
- `throttled` — wait `retryAfterMs`, retry the identical call with the same nonce.
- `declined` — the person said no; nothing changed. Do not retry.

## Parity method

1. `list_environments` to get the canonical environment list. If none exist and the plan requires them, create them first and re-read.
2. For each environment, call `list_environment_keys` with `limit: 50`. If the result appears capped or the environment has many keys, repeat with `search` or paging so no key is silently missed.
3. Build a matrix:

| Key | Development | Staging | Production | Restricted | Expected parity |
| --- | --- | --- | --- | --- | --- |
| `DATABASE_URL` | Set | Not set | Not set | yes | all |
| `RESEND_API_KEY` | Not set | Not set | Not set | yes | Staging + Production (test/live) |
| `SITE_URL` | Set | Not set | Not set | no | all |
| `STRIPE_WEBHOOK_SECRET` | absent | absent | Not set | yes | Production only (live webhooks) |

4. Compare actual vs expected parity. Distinguish "key missing because never declared" from "key declared but value not set". Both block work differently: the first needs declaration, the second needs a person to enter a value in the app.
5. Declare missing keys with `create_environment_variable`. Keep notes specific to the environment where values differ significantly (test vs live; local vs hosted).
6. Validate by re-reading keys; report updated matrix. Use `environment-documentation` if the matrix should live in a project document.

## Ordering and descriptions

- `position` 0 is first. Typical order: Development 0, Staging 1, Production 2.
- If two environments exist with clear names but wrong order (Production before Development), MCP cannot reorder them. Mention this to the user and ask an admin to adjust in the app; do not recreate environments to force order.
- Descriptions should state purpose and host class, for example: `Client review environment at staging.example.com; uses test payment keys.` Do not include credentials, tokens, or URLs containing secrets.

## Gaps and boundaries

| Request | Honest response |
| --- | --- |
| "Delete the old `dev2` environment" | No delete tool exists. A project admin can handle it in the app; MCP cannot. |
| "Rename `prod` to `Production`" | No update tool exists. Ask an admin to rename it in the app. |
| "Move Production above Staging" | No reorder tool exists; `position` is only set on create. |
| "Set these values for me" | No value tool exists. Declare key names if missing and ask a person to set values in the app. |
| "Copy values from Staging to Production" | Values are never readable and should not be copied blindly; tell the person to configure Production values in the app. |

## Multi-environment declaration example

If the user asks to "set up envs for the booking app", confirm hosts first. Suppose Development exists (`env_dev`) and the user confirms a Staging host and Production host.

```json
// create_environment
{
  "projectId": "prj_bookings",
  "name": "Staging",
  "description": "Client review environment for the booking app; uses test payment and email keys.",
  "position": 1,
  "clientNonce": "env-create-staging-01"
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

Only after both report `executed` should you read `list_environments` and proceed to key parity.

## Edge cases

- **Empty project with no environments:** check whether the project is actually built and hosted before creating anything. A brand-new project with no host may only need a planned matrix in a document, not environments yet.
- **Existing names differ only by case:** treat them as possible duplicates; report them rather than creating a third.
- **Environment id looks like a name:** ids are opaque; always use the `id` returned by `list_environments`, never the display name or a slug you construct.
- **Write blocked by connection mode:** check `get_agent_context`; if write is blocked, present the plan and stop.
- **Partial batch failure:** if one environment was created and a second failed, report exactly which exists, resume from the failed one after a fresh read, and never duplicate the created one.
