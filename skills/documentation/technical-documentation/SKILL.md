---
name: technical-documentation
description: >-
  Plans and writes professional technical documents in Ultra Handoff: project briefs, setup guides, API references, technical specifications, architecture documents, onboarding guides, runbooks and release notes. Use when the deliverable is a structured technical document, not just formatting.
---

# Technical Documentation

A technical document succeeds when its intended reader can act on it without asking the author what a section means. Choose a document shape from the reader and decision, then write only verified facts.

## When to use

- A project needs a readable technical artifact for engineers, operators or clients.
- A rough explanation must become a durable specification, guide or reference.

**Do not use for:** Pure markdown syntax repair (use document-formatting) or updating an existing doc without changing its structure (use documentation-maintenance).

## Scope and non-negotiable rules

- Every document has one audience, one purpose and one primary owner or maintenance trigger.
- Default to internal. Mark a document shared only when clients should read it and the content contains nothing internal.
- Separate confirmed facts, decisions, assumptions and open questions.
- Do not invent commands, endpoints, metrics, SLAs or test results. Mark unverified items explicitly.
- Keep one topic per document. Split oversized material instead of approaching the 64,000-character limit.

## Inputs to establish

1. Audience: implementer, operator, reviewer, new team member or client.
2. Purpose and the action the reader should take afterwards.
3. Known facts and source references; explicitly list unknowns.
4. Existing docs from `list_documents` so you extend rather than duplicate.
5. Visibility and document `kind`.

## Workflow

1. Call `get_agent_context` and confirm write scope.
2. Call `list_documents` with project search and read overlapping docs with `get_document`.
3. Choose the shape from references/guide.md and list the reader questions it must answer.
4. Draft in plain language first: goal, scope, prerequisites, steps/contract, verification, troubleshooting, open questions.
5. Decide visibility and kind; use a consistent title and headings.
6. Call `create_document` with a fresh nonce and, when relevant, `milestoneId`.
7. If the result is executed, read back with `get_document` and test the instructions mentally or in an external environment.
8. Link the document to relevant milestones with `link_document`; set `isPrimary` only for an agreed shared requirement.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_documents` / `get_document` | Find duplicates and existing structure before writing. |
| `create_document` / `update_document` | Body is markdown ≤64,000 characters; update replaces the whole body; pass `expectedUpdatedAt`. |
| `link_document` | Connect doc to milestone after creation; `isPrimary` changes requirement precedence. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Use a setup guide for repeatable environment construction, an API reference for a consumer contract, a spec for testable behaviour, an architecture doc for structure/tradeoffs and a runbook for a time-pressured operator.
- Prefer examples that can be copied over abstract descriptions.
- Write prerequisites before steps; write expected results after each critical step.
- Put decisions in a short table with rationale and date; put unresolved issues in an explicit Open questions section.

## Validation

1. Every stated command/endpoint/value is sourced or labelled proposed.
2. The document answers every reader question listed during planning.
3. No secret values or internal-only details appear in a shared document.
4. Headings and tables survived conversion (read back).

## Failure handling

- approval_required — Report draft as pending; do not link it as if live. — Approve, then verify.
- stale update — Re-read and merge rather than replacing another author's changes. — Retry with new timestamp.
- over length — Split into linked documents. — Create smaller focused docs.

## Common mistakes

| Bad | Good |
|---|---|
| Writing a generic essay titled Documentation | Starts from the reader's task and includes commands, contracts, acceptance and troubleshooting. |
| Publishing internal cost/architecture notes as shared | Chooses internal unless every line is safe for the client. |
| Claiming setup works without running it | Labels verification as not performed or records actual evidence. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
