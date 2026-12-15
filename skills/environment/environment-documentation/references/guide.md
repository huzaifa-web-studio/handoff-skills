# Environment Documentation — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Env reference document structure

1. Purpose and scope (which environments).
2. How values are managed: keys live in Handoff; values are set by people; agents never see values.
3. Required variables table: key, environment, purpose, secret, restricted, who sets, source process.
4. Optional variables table.
5. Setup order and verification (check row shows set, run app smoke check).
6. Rotation and incident process.
7. Gaps/unknowns and last verified date.

## Example table

| Key | Environment | Purpose | Restricted | Set by | Placeholder |
|---|---|---|---|---|---|
| `DATABASE_URL` | Development | Local test database | no | Developer | `<set-in-handoff>` |
| `STRIPE_SECRET_KEY` | Production | Payment API | yes | Project admin | `<set-in-handoff>` |

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
