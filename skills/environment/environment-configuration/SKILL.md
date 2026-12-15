---
name: environment-configuration
description: >-
  Design, create and compare Ultra Handoff project environments such as
  Development, Staging and Production, including ordering, descriptions and key
  parity across environments. Use when someone asks to set up environments,
  add a staging or production environment, order environments, check parity, or
  plan which keys belong in each environment.
---

# Environment Configuration

Environment configuration is deciding **where the project actually runs** and laying out those environments cleanly in Ultra Handoff. The MCP surface can list environments and keys, create environments, and declare variable keys. It cannot rename, reorder, edit, or delete an environment, and it never handles values.

## When to use / do not use

Use this skill when a project needs its environment set laid out or audited: "create Staging and Production", "why is Development listed after Production?", "which keys exist in Development but are missing in Production?", or "plan environment parity".

Do not use it for adding one variable to an existing environment — use `environment-variable-management`. For secret-handling incident response or `restricted` policy review, use `environment-security`. For writing the parity matrix into a project document, use `environment-documentation`.

## Scope and non-negotiable rules

- **Only real places the code runs get an environment.** Do not invent Staging because it sounds professional. If there is no staging host, declare Development and Production and record that Staging is absent.
- **Create only, no edit or delete.** `create_environment` is the only environment-mutation tool. There is no MCP tool to rename, re-describe, reorder, update, delete an environment, or delete variables. Changes to an existing environment go through a person in the Handoff app.
- **Project admins and owners only** can create an environment. A refusal is a boundary; do not work around it by creating a differently named duplicate.
- **Name environments the way the team talks:** `Development`, `Staging`, `Production`. Avoid `dev2`, `test-env`, `prod-final`.
- **Writes count only when `executed`.** `pending` / `approval_required` is not created. `throttled` means wait `retryAfterMs` and retry the same call with the same `clientNonce`.
- **Never a value.** Configuration compares key presence and set status only. Never ask for or write secret values; a person fills values in the app.

## Inputs to establish

1. `projectId` — resolve with `list_projects` or `get_project` if not certain.
2. Confirmed list of real runtime places: local development, preview/staging host, production host. Ask the user; do not infer from a framework.
3. Existing environments from `list_environments({ projectId })`.
4. For parity work, existing keys per environment from `list_environment_keys`.
5. The expected key parity plan (which keys each environment needs) and owners for values.
6. Current admin/owner status and approval mode from `get_agent_context` or `get_project`.

## Workflow

1. Call `get_agent_context` when permissions or write mode are uncertain; call `list_projects` / `get_project` to confirm the project and capability.
2. Read existing environments with `list_environments({ projectId })`. Match names case-insensitively but report exact stored names.
3. Propose a short environment plan: name, purpose, `position`, description. Show it before mass creation. State any environment you are deliberately not creating and why.
4. Confirm the plan fits the real hosts. If the user did not specify hosts, ask only what changes the plan.
5. For each confirmed missing environment, call `create_environment` with `projectId`, `name`, optional `description` (≤ 500), optional `position` (0–99) and a unique `clientNonce`.
6. For each result, check `executed` before continuing. If `pending` / `approval_required`, stop and report that environment as awaiting approval.
7. For parity work, loop `list_environment_keys` for each environment (page or search as needed; output is capped near 8,000 characters) and build a presence matrix of key × environment × restricted × Set/Not set.
8. Declare missing keys only where the agreed parity plan requires them, using `create_environment_variable` with notes and `restricted` set correctly. Treat each environment/key pair as its own logical action with its own nonce.
9. Validate by re-reading `list_environments` and, where keys changed, `list_environment_keys` for each touched environment. Report gaps and who sets what in the app.

## Tool rules

| Tool | Required | Optional / limits | Notes |
| --- | --- | --- | --- |
| `list_environments` | `projectId` | — | Returns names, ids, variable counts. Never a value. |
| `create_environment` | `projectId`, `name`, `clientNonce` | `description` ≤ 500; `position` 0–99 | Admin/owner only. `name` 1–80 characters. Creates an empty environment. |
| `list_environment_keys` | `projectId`, `environmentId` | `search` ≤ 100; `limit` 1–50 | Key name, note, `restricted`, set status. Never a value. |
| `create_environment_variable` | `projectId`, `environmentId`, `key`, `clientNonce` | `note` ≤ 500; `restricted` | Declares a missing key as `Not set`. Key 1–200 characters. No value field. |

- `position` orders environments in the UI; use 0-based ascending order matching the delivery flow (Development 0, Staging 1, Production 2). Omit it only when order does not matter; you cannot reorder later through MCP.
- `create_environment` does not create keys. Call `create_environment_variable` separately.
- Descriptions explain where the project runs and what the environment is for. Never put credentials or URLs with embedded credentials in a description.

## Decision rules

Choose the environment set by real deployment topology:

| Project shape | Environments | Notes |
| --- | --- | --- |
| Static site on a host with previews | Production only | Previews are not a managed environment unless the team tracks one. |
| App with database and auth | Development, Production | "Development" can cover local and branch previews if that is how the team talks. |
| Client work with a review step | Development, Staging, Production | Staging is real only if a host exists. |
| Payments or money movement | Development, Staging, Production | Use test credentials in Development and Staging; live credentials only in Production. |

Parity rules:

- Use the **same key name** across environments; values differ per environment. Never create `STRIPE_SECRET_KEY_PROD`.
- Keep parity intentional: a key may be required in Production only (for example a live-only webhook secret) if that is recorded as a deliberate difference, not an accidental omission.
- Check restricted flags on each declared key; secrets are restricted, public prefixes (`NEXT_PUBLIC_*`, `VITE_*`) are not.
- If a key exists in one environment for local-only reasons, mark that difference explicitly in the parity report instead of copying it everywhere.

## Validation

- Re-read `list_environments` and confirm each created environment appears once with the intended exact name and ordering position.
- Re-read keys for every environment you touched; confirm declared key names exist, have the intended `restricted` flag and show `Not set` until a person fills them.
- Re-check counts for unexpected duplicates caused by retries.
- Report the final matrix factually: existing, missing, declared-not-set, set (as reported), and any item needing a person in the app.

## Failure handling

- **Permission denied (not admin/owner):** state that environment creation is admin/owner-only and ask a project admin to create it in the app. Do not create a different environment as a substitute or keep retrying.
- **`pending` / `approval_required`:** the environment is not created yet. Tell the person it awaits approval and continue only after a result reports `executed`. Retry with the same `clientNonce` when the client confirms.
- **`throttled`:** wait `retryAfterMs`; retry the identical call with the same nonce. Never create duplicate environments or keys with new nonces.
- **Name already exists:** re-read `list_environments`. If an environment with that name exists, use it; do not create `Staging 2`. If an existing environment is misnamed or misordered, explain that MCP has no update/delete tool and ask an admin to adjust it in the app.
- **User asks to delete or rename an environment:** explain deletion/rename is unavailable through MCP; offer to create the correctly named environment only if the user confirms, and note that the old one must be handled in the app by a person.
- **Tool output capped:** page or narrow with `search` on `list_environment_keys`; never infer missing keys from a truncated list.

## Common mistakes

- **Bad:** inventing Staging for a one-page brochure site. **Good:** Production only, with a note that previews are not tracked as an environment.
- **Bad:** creating `Production` before confirming the project has a production host. **Good:** ask which hosts exist, show the plan, then create.
- **Bad:** "I'll reorder Development to position 1 later." **Good:** set `position` at creation because no reorder tool exists.
- **Bad:** creating `DATABASE_URL_PROD` in Production. **Good:** use `DATABASE_URL` in each environment that needs it.
- **Bad:** treating a declared key as configured after `create_environment_variable`. **Good:** report `Not set` and tell a person to enter the value in the app.

## Files in this skill

- [references/guide.md](references/guide.md) — environment topology, schema details, parity method and edge cases.
- [templates/record.md](templates/record.md) — environment plan and parity matrix template.
- [examples/example.md](examples/example.md) — worked setup of Development, Staging and Production with exact calls.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios for this skill.
