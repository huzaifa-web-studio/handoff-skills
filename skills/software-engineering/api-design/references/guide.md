# Api Design — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## API spec checklist

- Base URL/versioning and environment differences (names only; no secrets).
- Auth scheme, scopes/roles, tenant boundary.
- Resource model and operation table (method/path/idempotency/auth).
- Request schema: types, required, bounds, validation messages.
- Response schema and examples for success.
- Error catalog: status/code/meaning/recovery.
- Pagination/filter/sort and limits.
- Concurrency/idempotency (ETag/expectedUpdatedAt/client keys).
- Rate limits/retries.
- Compatibility/deprecation policy and migration notes.
- Open questions.

## Example operation table

| Operation | Auth | Idempotent | Success | Main errors |
|---|---|---|---|---|
| `POST /projects/{id}/milestones` | write scope | clientNonce | 201 milestone id | 403, 409 stale, 422 validation |

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
