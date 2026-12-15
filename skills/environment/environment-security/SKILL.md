---
name: environment-security
description: >-
  Protects secrets while working in Ultra Handoff: classifies sensitive values, chooses restricted environment keys, writes placeholders only and responds to accidental secret exposure. Use for secret handling, env variable security, access levels or leaked credentials in content.
---

# Environment Security

Ultra Handoff MCP never reveals environment values. The agent can see key names, notes, restricted flags and whether a value is set. Your job is to keep values out of every tool argument and conversation output.

## When to use

- You are about to document configuration or handle a sensitive value.
- A secret may have been pasted into chat, a document, comment, message or log.

**Do not use for:** Generic infrastructure hardening (use security-review) or creating env key rows (environment-variable-management).

## Scope and non-negotiable rules

- Never ask a user to paste a secret into chat. Tell them to set it in Handoff.
- Never echo a secret-shaped value in a reply, document, comment, message, plan, example or log. Use `<set-in-handoff>`, `<redacted>` or the key name only.
- Do not treat a key row or "set" flag as proof the value is correct.
- restricted variables require an admin to reveal in the app. Choose restricted for credentials and production secrets where appropriate.
- A leaked credential must be rotated outside Handoff; removing text from a document does not revoke it. MCP cannot delete documents or messages.

## Inputs to establish

1. Which values are secret vs ordinary config (URLs, feature flags, public keys).
2. Where the secret was exposed and who could see it.
3. Environment id/name and existing key metadata from list_environment_keys.

## Workflow

1. If a user pastes a secret, do not repeat it. Warn them to rotate it and remove it wherever it was written.
2. Classify needed keys; check list_environment_keys to avoid duplicates.
3. For documentation, write only key names and placeholders. For structure, create_environment_variable with restricted as appropriate.
4. If exposure is in existing Handoff content, locate it via reads (redact in your answer), then update the doc/comment if permitted and if a tool supports it; no delete exists for messages/comments.
5. Report to the project owner and record follow-up work in a milestone only if asked.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_environment_keys` | Safe metadata only; never returns values. |
| `create_environment_variable` | Declares key, note and restricted; no value parameter. |
| `update_document` / `update_comment` | Use to remove a leaked value while preserving content; only own comments can be edited. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Public: URLs, ports, flags, non-sensitive names. Sensitive: API keys, tokens, passwords, private keys, webhook signing secrets, database URLs with credentials.
- When unsure, treat as secret until the owner classifies it.
- Shared docs and client channels must contain no internal secrets or sensitive topology.
- Placeholders must be unmistakable and not look like valid credentials.

## Validation

1. No secret value appears in your output, tool calls or created/updated content.
2. Exposed credential is clearly marked for rotation.
3. Restricted flags and reasons are appropriate; user knows a person must set values in the app.

## Failure handling

- Secret in user message — do not repeat; advise rotation and safe re-entry in app.
- Existing comment cannot be edited (not yours) — report it to the owner and ask them to handle in app.
- Create denied/pending — do not claim a variable row exists.

## Common mistakes

| Bad | Good |
|---|---|
| Echoing the pasted key to confirm it | Say "the value you pasted should be rotated" without repeating it. |
| Using a realistic fake key in docs | Use `API_KEY=<set-in-handoff>`. |
| Marking all variables unrestricted | Use restricted for secrets. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
