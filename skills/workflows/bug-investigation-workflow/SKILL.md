---
name: bug-investigation-workflow
description: >-
  Coordinates a bug from report through triage, investigation, fix planning, verification and communication in Ultra Handoff. Use for end-to-end bug handling across milestones, docs and comments. MCP cannot reproduce bugs or run tests itself.
---

# Bug Investigation Workflow

Compose bug-investigation, testing-and-qa, task-management, task-comments and release-management. Use existing milestones when appropriate; avoid duplicate bug records.

## When to use

- A bug is reported and needs a tracked investigation/fix outcome.
- A recurring defect or vague report needs structure and follow-up.

**Do not use for:** Pure root-cause analysis in chat without Handoff records (use bug-investigation), or urgent live incident command without access to systems.

## Scope and non-negotiable rules

- State evidence provenance: supplied logs, external tool actually used, or unknown. Never fabricate reproduction/logs.
- Scope change to fix (new feature, admin tooling) requires a change request. Existing milestone criteria may be updated only through proper approval/lock rules.
- Do not tick verification criteria or set done without evidence and authority.
- No logs/tests/repo/deploy tools via MCP. Code fixes occur externally; Handoff holds plan/evidence.

## Inputs to establish

1. Bug symptom/impact, reporter, environment/version and evidence.
2. Project and candidate milestones; existing bug docs/comments and ownership.
3. Severity/priority source; who can authorize scope.

## Workflow

1. Read board/milestones and search docs/comments for existing bug record; check duplicates.
2. Triage: expected vs actual, severity, affected area, reproduce or mark not reproduced.
3. Create/update investigation doc with observed facts/hypotheses; ask for missing evidence.
4. Plan fix: scope, regression test, rollout/rollback. Use existing milestone or create separate milestone if independently deliverable/owner; checklist criteria observable; dependencies prose.
5. Assign only with evidence/authorization; if scope grows, create change request and stop scope edits until accepted.
6. After external fix/test evidence, write test report, tick criteria with evidence, move status appropriately, communicate resolution and remaining risk.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `search` / `list_milestones` / `get_milestone` | Duplicate/context reads. |
| `create_document` / `update_document` | Investigation and verification records. |
| `create_milestone` / `update_milestone` / `toggle_checklist` | Track fix/verification. |
| `create_comment` | Updates and handover. |
| `create_change_request` | Scope expansion control. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Critical live outage: prioritize immediate mitigation/communication; record what is known rather than writing a perfect report first.
- Separate mitigation from permanent fix; track both if needed.
- If no reproduction, record evidence needed and confidence before promising ETA.
- Severity from impact; scheduling priority is owner decision.

## Validation

1. Bug case documented with facts/hypotheses/status; no fabricated evidence.
2. Fix milestone/criteria have observable regression checks.
3. Scope change handled formally.
4. Verification evidence linked before closure; residual risk stated.

## Failure handling

- evidence inaccessible — record checks not run and request artifacts.
- create pending approval — report pending, no duplicate.
- stale milestone — re-read before update.
- partial failure — list created docs/milestones and resume missing.

## Common mistakes

| Bad | Good |
|---|---|
| Marking bug fixed because patch described | Require external verification evidence. |
| Creating a milestone per comment | One bug outcome milestone, comments for detail. |
| Silently widening scope | Change request. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
