---
name: api-design
description: >-
  Designs and reviews HTTP/API contracts (resources, authentication, errors, pagination, versioning, idempotency, compatibility) and records the specification and follow-up work in Ultra Handoff. Use for API specs, endpoint reviews or contract changes. MCP cannot inspect or modify a running implementation.
---

# Api Design

Produce a precise consumer-oriented contract: what the caller sends, receives, can rely on and how failures behave. Record it in a Handoff document; use change requests for breaking scope changes.

## When to use

- A team needs an API contract or review before implementation.
- An existing API change needs impact assessment and a written spec.

**Do not use for:** Implementing endpoints, calling live APIs or claiming repository verification through MCP.

## Scope and non-negotiable rules

- Separate confirmed existing behaviour from proposed design. Do not claim endpoints exist unless you read implementation evidence supplied outside MCP.
- Treat breaking changes (field removal, type change, semantics/auth change) as change requests when they affect agreed scope.
- Never place real tokens/keys in docs; use auth scheme descriptions and placeholders.
- No formal API object exists in Ultra Handoff; the contract lives in docs (kind reference/requirement) and diagrams.

## Inputs to establish

1. Consumer(s), core use cases, existing contract or implementation evidence.
2. Auth model, data sensitivity, expected volumes/limits, compatibility policy.
3. Project, milestone and docs from reads.

## Workflow

1. Read project docs/milestones and existing API docs with list_documents/get_document; avoid duplicate spec.
2. Define resources/operations, request/response schemas, auth/authorization, errors, pagination/filtering/idempotency, rate limits, versioning and examples.
3. Call out breaking vs additive changes and open questions.
4. Write/update spec with create_document/update_document and link_document. If scope changes, create_change_request.
5. Optional diagram via diagram tools after catalog. Verify doc read-back and consistency.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_documents` / `get_document` | Existing contract and decisions. |
| `create_document` / `update_document` | API spec markdown; update whole body with expectedUpdatedAt. |
| `link_document` / `create_change_request` | Attach spec to milestones; formalize breaking changes. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Resources and operations before field-level schemas; define naming/versioning rules once.
- Error model consistent (code, message, field details, request id); do not rely on HTTP status alone.
- Pagination cursor vs offset tradeoffs; idempotency keys for unsafe retried writes.
- Examples with placeholders only.

## Validation

1. Spec includes auth, every operation, request/response, error cases and at least one example per operation.
2. Breaking changes identified with migration/compatibility.
3. No unsupported claims about live implementation.

## Failure handling

- write pending approval — report doc pending.
- stale doc — re-read/merge.
- missing implementation evidence — label contract as proposed and list verification needed outside MCP.

## Common mistakes

| Bad | Good |
|---|---|
| Listing endpoint names with no error/auth semantics | Include full contract and errors. |
| Sneaking a breaking field change into a spec update | Raise change request and compatibility plan. |
| Pasting example prod tokens | Use placeholders. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
