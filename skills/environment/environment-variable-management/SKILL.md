---
name: environment-variable-management
description: >-
  Declare, audit and track environment variable key names and notes in Ultra
  Handoff projects without ever handling values. Use when someone asks to add
  an environment variable or env var, declare a key, check which variables are
  set or missing, write a key note, mark a new key restricted, or ask a person
  to set a value in Handoff.
---

# Environment Variable Management

Ultra Handoff stores the **names, notes, restricted flag and set status** of environment variables. It never gives an agent a value. Declaring a key is an organisational act: it tells a person what to create, where to get it and whether it is a secret.

## When to use / do not use

Use this skill when the task is about variable keys inside an existing environment: checking whether a key exists or has a value set (`list_environment_keys`), declaring a missing key (`create_environment_variable`), improving a note, or choosing the `restricted` flag for a new key.

Do not use it to create or order environments (use `environment-configuration`), to review secret-handling posture or a leak (use `environment-security`), or to write setup docs and parity matrices (use `environment-documentation`). If the environment does not exist yet, create it first with `create_environment` (project admin/owner only) or ask a person to do so.

## Scope and non-negotiable rules

- **Metadata only.** The only readable facts are key name, note, `restricted` flag and whether a value is set. No tool reveals, sets, updates, rotates, exports or deletes a value, a variable or an environment.
- **Never ask for a secret in chat.** Never accept, echo, repeat, summarise or pass a secret value to any tool. `create_environment_variable` has no value parameter; a new row shows `Not set`.
- **A person sets the value in the Handoff app.** Marking a key declared is not configuring it. Never say "configured", "ready" or "key set" when `set` is false or you have not re-read it.
- **No secret material in notes.** Notes are read by people and may appear in client-visible project context. A note explains the key; it never contains a value, prefix-embedded token or real credential sample.
- **No delete or edit tool for keys.** There is no update or delete for a variable key. If a key exists with the wrong name, note or flag, tell the person which existing tool-free fix is needed in the app.
- **Honest write results.** A write counts only when the result reports `executed`. `approval_required` or `pending` means wait or ask, not success. `throttled` means wait `retryAfterMs` and retry the identical call with the same `clientNonce`.

## Inputs to establish

1. `projectId` — from `list_projects` or already known; never invent an id.
2. `environmentId` — from `list_environments({ projectId })`; pick the environment by exact name, never assume.
3. Exact key name as the code reads it — ask if the request is vague ("the API key"). For new names follow the naming rules below.
4. Purpose, source and format for the note, and who owns the value.
5. Whether the key grants access (`restricted: true`) or is public configuration.
6. Whether work is blocked until a value is set; if so, say which milestone is affected.

Call `get_agent_context` first when you are unsure of granted scopes, approval mode or whether writes are blocked.

## Workflow

1. Confirm project and environment context with `get_agent_context` (when uncertain), `get_project` or `list_projects`, then `list_environments`.
2. Read existing keys with `list_environment_keys` (use `search` for a long list; page with `limit` ≤ 50 until complete). Compare using the exact key string, case-sensitively.
3. If every requested key exists, do not create duplicates. Report each key's `restricted` flag and whether its value is set; say what remains for a person to do in the app.
4. For each missing key, call `create_environment_variable` with `projectId`, `environmentId`, `key`, a complete `note`, the right `restricted` value and a fresh `clientNonce`.
5. Check each result literally. Continue only on `executed`; stop or report on `pending` / `approval_required`; wait on `throttled`.
6. Validate by calling `list_environment_keys` again with `search` for the key and confirm the row exists, the `restricted` flag matches and the value is still `Not set`.
7. Tell the person, in one message, which key names to fill in the Handoff app and on which environment. If a milestone is blocked, leave at most one consolidated milestone comment with `$KEY` chips and a `statusNote` if appropriate; never one comment per key.

## Tool rules

| Tool | Required arguments | Returns / limits |
| --- | --- | --- |
| `list_environments` | `projectId` | Environment names, ids, variable counts. Never a value. |
| `list_environment_keys` | `projectId`, `environmentId`; optional `search` (≤100), `limit` (1–50) | Key names, notes, `restricted`, whether a value is set. Never a value. Output capped near 8,000 characters. |
| `create_environment_variable` | `projectId`, `environmentId`, `key`, `clientNonce`; optional `note` (≤500), `restricted` | Creates a `Not set` row. `key` is 1–200 characters. No value field exists. |

- `clientNonce`: 8–64 characters from `A-Z a-z 0-9 _ -`; one per logical creation. Reuse only to retry the identical call after a lost response, approval or throttle.
- `search` in `list_environment_keys` matches key names; it is not a value search.
- Environment chips in milestone comments and project content use `$KEY` (for example `$DATABASE_URL`). Chips reference the key, not its value. In documents and README files use a placeholder such as `DATABASE_URL=<set-in-handoff>` instead.
- If you mention a key to a person in Handoff content, write the key name in backticks or as the `$KEY` chip; never write a sample value.

## Decision rules

- **Naming is advice, not validation.** Suggest `UPPER_SNAKE_CASE` matching what the code reads. The schema only enforces 1–200 characters, so do not claim a key was rejected for style. Use the code's exact name when one exists; renaming to look tidy breaks the build.
- **No environment name in the key.** `DATABASE_URL` on Staging and `DATABASE_URL` on Production are the same key with different values in different environments. Do not create `DATABASE_URL_PROD`.
- **Provider prefixes** help readability: `STRIPE_SECRET_KEY`, `RESEND_API_KEY`, `SENTRY_DSN`.
- **Public variables are not secrets.** Framework-exposed names such as `NEXT_PUBLIC_*` or `VITE_*` ship to the browser. Leave `restricted` false and do not treat them as secret. Do not mark public configuration restricted "to be safe"; over-marking makes the flag meaningless.
- **Set `restricted: true`** for anything that grants access: database URLs with credentials, provider secret keys, signing keys, tokens, private webhook secrets, service-role keys. Restricted keys require an admin to reveal them in the app; the agent still never sees them.
- **A useful note answers five things:** what it is and its purpose; where to get it (exact dashboard path or command); its shape or prefix so a wrong paste is obvious; who owns it; whether it differs per environment.
- **Declare only keys the project needs now** or has concretely committed to. Speculative keys create noise and liability.
- **No update tool exists.** If an existing key has a weak note or wrong `restricted` flag, report it and ask a project admin to correct it in the app. Do not create a duplicate key as a workaround.

## Validation

Re-read with `list_environment_keys` before reporting. Confirm for each key:

- the exact key name exists in the intended environment;
- `restricted` matches the intended classification;
- the value status is `Not set` (the expected state after creation) and you say "declared, value not set";
- no duplicate rows were created by a retry or an earlier attempt.

If a person says they have since set the value, re-read to check whether the status now shows set; still never ask for or display the value.

## Failure handling

- **`pending` / `approval_required`:** the key does not exist yet. Tell the person the action is waiting for approval in the client or Handoff approval inbox and do not describe the key as declared. When the person confirms, the client retries the identical call with the same `clientNonce`.
- **`throttled`:** read `reason`, `retryAfterMs` and `hint`; wait before retrying with the same `clientNonce`. Never fire repeated calls or fresh nonces.
- **Permission denied or `writeBlocked`:** only project admins/owners can create environments, and connection scopes may block writes. Report the boundary and ask a person to act in the app; do not look for another route.
- **Environment not found:** re-read `list_environments`. Do not guess an id or create a look-alike environment silently.
- **Stale or unexpected state:** re-read keys; if a human changed a note or flag, report current state rather than claiming your earlier intent.
- **Blocking key with no value:** the milestone is not ready. Say exactly what is blocked and ask the owner to set the value in the app; if the workflow requires a blocked status, use `update_milestone` with `status: "blocked"` and a specific `statusNote`.

## Common mistakes

- **Bad:** "I added `RESEND_API_KEY` and it's configured." **Good:** "`RESEND_API_KEY` is declared on Staging and the value is Not set. Set it in the Handoff app."
- **Bad:** asking "paste the key here and I'll add it." **Good:** "I declared the key name; enter the value in Handoff so it never passes through chat."
- **Bad:** writing `note: "API key"` or putting a sample `re_...` token in the note. **Good:** a note naming the Resend dashboard path, sending-only permission, prefix, owner and environment difference.
- **Bad:** creating `STRIPE_SECRET_KEY` in every environment because it exists somewhere. **Good:** declare only on environments the project actually uses, after confirming the layout.
- **Bad:** marking `NEXT_PUBLIC_SITE_URL` restricted. **Good:** leave public config unrestricted and reserve `restricted: true` for access-granting secrets.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules, schemas, note template, edge cases and audit output.
- [templates/record.md](templates/record.md) — key declaration and audit record structure.
- [examples/example.md](examples/example.md) — worked request with exact tool calls, validation and failure branch.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios for this skill.
