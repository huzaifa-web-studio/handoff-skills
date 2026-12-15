---
name: environment-documentation
description: >-
  Documents Ultra Handoff environment configuration safely: key inventories, purpose, environments, ownership, placeholders, verification steps, rotation and handover without secret values. Use when writing setup/env reference docs or handing project configuration to a person.
---

# Environment Documentation

Environment docs are instructions for a person who will set values in Handoff. They name keys, explain purpose and where to obtain values, and show non-secret placeholders only.

## When to use

- A project needs env configuration docs or onboarding instructions.
- You need to summarize environment keys across environments for handover.

**Do not use for:** Designing stack-specific config layouts (environment-configuration) or secret incident response (environment-security).

## Scope and non-negotiable rules

- Never include a real value, even in examples or logs.
- State the environment, key, purpose, who sets it, whether restricted, and how to verify presence (not correctness) via the app.
- Use `$KEY` only in project content where it renders as an environment chip; in code fences/plain docs use `KEY=<set-in-handoff>`.
- Distinguish required vs optional keys and environment-specific differences.
- Leaks require rotation guidance, not just text edits.

## Inputs to establish

1. Project id and environments from list_environments.
2. Variable metadata from list_environment_keys per environment.
3. Audience: new developer, operator or handover recipient.

## Workflow

1. get_agent_context; read `list_environments` and `list_environment_keys` for each relevant environment.
2. Group keys by service/purpose and mark required/optional, secret/non-secret, restricted.
3. Write the doc with placeholders, setup order, verification steps and rotation contact process.
4. Create/update the document via documentation tools; default internal unless reviewed client-safe.
5. Read back get_document and scan for any accidental value.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_environments` / `list_environment_keys` | Source for names, counts, notes, flags and set/unset status. |
| `get_document` / `create_document` / `update_document` | Persist env guide; markdown only, placeholders only. |
| `link_document` | Attach env guide to setup/deployment milestones when relevant. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Group by environment or by service depending on reader task; a matrix is useful for comparing environments, per-environment sections for setup.
- Say "Set in Handoff → Project → Environment" rather than telling users to edit a shared `.env` file in production.
- If a value source is a password manager or provider console, name the source process, not the secret.
- For client-facing docs, avoid internal service names and secret requirements that should not be exposed.

## Validation

1. Every key list matches fresh reads at authoring time.
2. No value-like strings; placeholders clearly not real.
3. Reader can tell which person/role sets each secret and how to verify it is set.

## Failure handling

- list call fails — report which environment could not be audited.
- doc update stale — re-read and merge.
- key missing — declare via environment-variable-management rather than inventing it in the doc.

## Common mistakes

| Bad | Good |
|---|---|
| Writing `DATABASE_URL=postgres://user:pass@host/db` | Write `DATABASE_URL=<set-in-handoff>` and the environment name. |
| Listing 40 keys in prose | Use a table grouped by service with purpose and owner. |
| Publishing env details as shared by default | Keep internal unless reviewed and client-safe. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
