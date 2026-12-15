---
name: documentation-review
description: >-
  Audits Ultra Handoff documents before sharing or handover for accuracy, completeness, audience fit, structure, stale claims, secret exposure and broken links. Use when asked to review docs, check client-readiness or verify documentation coverage.
---

# Documentation Review

Review is evidence-based. Read the actual stored document and compare it with the milestone, project records and stated requirements; do not grade prose from its title.

## When to use

- A document will be shared with a client or used for onboarding, release or operations.
- Docs seem inconsistent, outdated or incomplete across a project.

**Do not use for:** Writing the document from scratch or only fixing markdown syntax.

## Scope and non-negotiable rules

- Read-only by default. Produce findings and recommended edits; do not modify without permission.
- Review the whole body, not just headings, and distinguish defects from optional style preferences.
- Check audience exposure: shared docs are client visible, and no secret values or internal-only notes may appear.
- A claim that a command/endpoint/test works must say whether it was verified and where evidence lives.
- Use severity: blocker, should-fix, suggestion.

## Inputs to establish

1. Document ids or coverage scope and intended audience.
2. The standard/checklist to review against (references/guide.md).
3. Related milestones and project context for consistency checks.

## Workflow

1. get_agent_context and project/project docs.
2. list_documents for coverage; get_document for each in scope.
3. Read linked milestones with get_milestone to compare requirements/claims.
4. Check accuracy, completeness, audience, structure, links, secrets and freshness.
5. Report findings with section references and concrete replacement suggestions.
6. Ask whether the user wants fixes applied through documentation-maintenance.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_documents` / `get_document` | Inventory and full text for review. |
| `get_milestone` | Compare linked scope/acceptance to doc claims. |
| `search` | Find duplicate or contradictory docs across workspace. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Block client sharing for internal-only content, exposed credentials, false claims or missing critical prerequisites.
- Do not mark a doc inaccurate merely because it is concise; check the reader can act.
- Flag assumptions and "not verified" statements as strengths, not defects, when honest.
- For missing capabilities, say the doc cannot be fully verified through MCP.

## Validation

1. Findings cite document section and evidence.
2. Each finding has severity and a specific action.
3. Review states what was checked and what could not be checked externally.
4. No files or visibility changed without separate confirmation.

## Failure handling

- document not found/forbidden — report access limitation, do not infer content.
- truncated/too long body — page via app or split; do not pretend to have reviewed unseen text.
- approval blocks edit — deliver findings first.

## Common mistakes

| Bad | Good |
|---|---|
| Editing while reviewing | Reports first; applies only on request. |
| Listing only typos | Checks accuracy, prerequisites, audience, freshness and exposure. |
| Approving based on headings | Reads full body and compares to linked work. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
