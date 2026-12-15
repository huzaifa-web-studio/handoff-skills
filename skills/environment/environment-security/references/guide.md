# Environment Security — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Exposure incident checklist

1. **Do not repeat** the value anywhere.
2. Identify where it appeared (chat, doc, comment, message, tool argument, log).
3. Tell the owner to **rotate/revoke** it in the provider; editing the text is not enough.
4. For Handoff documents: read, replace the value with a key reference, update with `expectedUpdatedAt` and verify.
5. For comments/messages: only your own comments can be edited with `update_comment`; messages have no edit/delete tool. Ask a person to handle them in the app.
6. Search for additional occurrences with `search` using the key name or surrounding context — never the secret value.
7. Record a follow-up milestone/security note only if the user wants tracking.

## Classification guide

- Passwords, API tokens, private keys, signing secrets, credential-bearing connection strings → restricted where appropriate, placeholders in docs, person sets value.
- Public URLs, feature flags, non-secret identifiers → normal config, still no fabricated values.
- A `restricted` flag enables admin-only reveal in the app; it does not hide the key name from members.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
