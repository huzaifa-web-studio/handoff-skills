# Environment variable management — detailed guide

## Model

An Ultra Handoff project can have environments (for example Development, Staging, Production). Each environment has a list of variable rows. A row holds:

| Field | Meaning |
| --- | --- |
| `key` | Variable name, 1–200 characters, stored exactly as given |
| `note` | Optional explanation, ≤ 500 characters |
| `restricted` | Whether revealing the value in the app requires an admin |
| `set` / value status | Whether a person has filled the value; shown as `Not set` otherwise |

There is **no value** in any MCP response and **no value parameter** in any MCP tool. This is a deliberate security boundary, not a missing feature to route around.

## Verified tool contracts

### `list_environments`

Input: `{ "projectId": "<id>" }`

Returns names, ids and variable counts for environments the person may read. Never a value. Use this first to map a human name such as "Staging" to an `environmentId`.

### `list_environment_keys`

Input: `{ "projectId": "<id>", "environmentId": "<id>", "search": "OPTIONAL", "limit": 50 }`

Returns variable names, notes, `restricted` flag and whether a value is set. Never returns a value. `search` is optional, max 100 characters. `limit` is 1–50. The overall tool output is capped near 8,000 characters, so page or narrow with `search` when an environment has many keys.

### `create_environment_variable`

Input fields:

- `projectId` (required)
- `environmentId` (required)
- `key` (required, 1–200 characters)
- `note` (optional, ≤ 500 characters)
- `restricted` (optional boolean)
- `clientNonce` (required, 8–64 characters, `[A-Za-z0-9_-]`)

The new row is created without a value and displays as `Not set`. The tool runs through the normal confirmed-write path: it may return `executed`, `pending`, `approval_required`, `throttled` or a declined result. Only `executed` means the key row exists.

## Naming conventions

`UPPER_SNAKE_CASE` is recommended, not enforced. Always prefer the name the code already reads.

| Situation | Suggested key |
| --- | --- |
| Database connection with credentials | `DATABASE_URL` |
| Payment provider secret key | `STRIPE_SECRET_KEY` |
| Transactional email key | `RESEND_API_KEY` |
| Error reporting DSN | `SENTRY_DSN` |
| Webhook signing secret | `STRIPE_WEBHOOK_SECRET` |
| Browser-exposed site URL | `NEXT_PUBLIC_SITE_URL` or `VITE_SITE_URL` |

Rules:

- Do not embed the environment name in the key. The environment is already the container.
- Do not create aliases (`DB_URL` and `DATABASE_URL`) for the same purpose.
- If the user gives lowercase or mixed case, use it verbatim only if the code expects it; otherwise ask before normalising, because renaming breaks a running app.

## Restricted flag

Set `restricted: true` when the value grants access or could be abused if read by an ordinary member:

- credentials in URLs (`DATABASE_URL` with user/password)
- provider secret/API keys
- service-role or admin keys
- signing secrets, JWT secrets, encryption keys
- private webhook secrets
- OAuth client secrets

Leave `restricted` false or omit it for configuration that is safe to show:

- public site/base URLs
- feature flags with no secret meaning
- public analytics IDs
- framework-exposed variables (`NEXT_PUBLIC_*`, `VITE_*`) that ship to the browser

Restricted affects who can reveal a value in the app (an admin). It does not hide the key name from people who can read the environment, and it does not grant the agent access to the value.

Because no update tool for variables exists, `restricted` can only be chosen at creation time through MCP. If an existing key has the wrong flag, ask a project admin to correct it in the app; do not recreate or duplicate the key.

## Note template

Write the note for a teammate who has never seen the integration:

```text
<What it is and what it is used for>. Get it at <exact dashboard path or command>.
Format: <prefix or shape, no real value>. Owner: <person or team>.
<Differs per environment / same across environments>.
```

Example:

```text
Resend API key used to send booking confirmation emails. Get it at Resend dashboard > API Keys > Create API Key with sending-only permission. Format: starts with re_. Test key is fine for Staging; Production needs a live key. Owner: @[Maya Chen](user_123).
```

Never put an actual prefix-complete key, token or password in a note. Naming a prefix like `starts with re_` is safe; pasting `re_abc123...` is not.

## Chips and placeholders

- In milestone comments and project content, `$KEY` (for example `$DATABASE_URL`) renders as an environment chip. It refers to a key, not a value.
- In documents, README files, `.env.example` and templates, use a placeholder: `DATABASE_URL=<set-in-handoff>`. Never write a realistic secret-shaped value.
- Chips only resolve for a reader who can read the relevant environment; a chip is not a way to move a value between people.

## Duplicate and existing-key handling

1. Compare key names exactly, case-sensitively.
2. If the key exists and is set: report `restricted` and "value is set" (if the response shows it); do not ask for the value.
3. If the key exists and is not set: do not create another row; tell the person it is waiting for a value in the app.
4. If the key exists with a weak note or wrong flag: report the gap and ask an admin to fix it in the app; MCP has no update tool for variables.
5. If `search` returns nothing, confirm the correct environment before creating; absence after filtering can also mean the search term is wrong.

## Audit output

When asked "what keys does Staging need / have?", produce a compact table:

| Key | Restricted | Value | Note quality / action |
| --- | --- | --- | --- |
| `DATABASE_URL` | yes | Set | OK |
| `RESEND_API_KEY` | yes | Not set | Person must set in app |
| `SITE_URL` | no | Not set | Person must set in app |

Never include a value column with actual content. Use "Set" or "Not set" only. If the list is truncated or capped, say so and continue paging or searching.

## Readiness and blocking

Declaring a key does not make a milestone ready. If work cannot proceed until a value is set:

- Tell the person the exact key, environment and what is blocked.
- If the workflow requires a status change, use `update_milestone` with `status: "blocked"` and a specific `statusNote` (required when blocked, ≤ 500 characters).
- Leave at most one consolidated milestone comment naming all needed keys, with `$KEY` chips, owner and where to get each value. Never one comment per key.
- Do not set `blocked` for a key unrelated to the current milestone; note it as a known gap instead.

## Edge cases

- **Environment missing:** `create_environment_variable` cannot create an environment. Use `create_environment` (project admin/owner) or ask a person. Do not invent an `environmentId`.
- **Write blocked / permission refused:** report it; do not try another environment or duplicate the environment to get around permissions.
- **Throttled:** respect `retryAfterMs` and retry the identical call with the same `clientNonce`. A new nonce creates a duplicate risk.
- **Person pastes a secret in chat:** do not repeat it, do not write it to any tool, tell them not to paste secrets and to set the value in Handoff; if it may have leaked, advise rotating it at the provider.
- **Person asks you to set the value:** explain that no MCP tool can set values; point them to the environment screen in Handoff.
