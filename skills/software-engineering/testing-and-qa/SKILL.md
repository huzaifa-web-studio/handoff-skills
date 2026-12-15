---
name: testing-and-qa
description: >-
  Plans risk-based testing and records QA evidence, gaps and defects in Ultra Handoff: test strategy, acceptance checks, test reports, status transitions and release readiness. Use for test planning, verification records or QA reviews. MCP does not run tests.
---

# Testing And Qa

Testing produces confidence through evidence. Plan what must be true, how it will be observed and what was not covered. Store test reports as Handoff documents (commonly kind `test`) linked to milestones; move status only when evidence supports it.

## When to use

- A milestone/feature needs test coverage planning or a verification report.
- Evidence must be assessed before marking acceptance or readiness.

**Do not use for:** Actually executing tests without a code/test environment; claiming unrun checks passed.

## Scope and non-negotiable rules

- MCP cannot run tests, open a browser or inspect CI. Only report results actually observed in an external environment the agent used or supplied evidence for.
- Distinguish passed, failed, blocked and not run. Missing evidence is not a pass.
- A checklist criterion may be ticked only with evidence. Status lifecycle: todo→in_development→in_testing→ready→in_review/done as appropriate; never skip verification straight to done.
- Keep test commands/inputs/results reproducible; redact secrets/tokens/personal data.
- Shared test reports are client-visible; keep internal security details out or use an internal doc.

## Inputs to establish

1. Milestone/feature acceptance criteria, risks, environments and supported platforms.
2. Available evidence: commands run, output, screenshots, known defects.
3. Document kind/visibility and linked milestone.

## Workflow

1. Read get_milestone, linked docs/spec and existing test reports.
2. Derive test conditions from acceptance, risks and failure modes: happy, boundaries, validation, auth, idempotency, migration, regression, accessibility/non-functional as relevant.
3. Execute externally where an environment exists; otherwise label plan/evidence gaps clearly.
4. Write test report document via create_document (kind `test`, visibility appropriate) with scope, environment, matrix, results, defects, not covered and evidence links.
5. Link via link_document; for each passed criterion with evidence call toggle_checklist. Set milestone status ready/in_review via update_milestone with expectedUpdatedAt when appropriate; never done unless authorized and evidence complete.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone` | Acceptance criteria/checklist ids and current status. |
| `create_document` / `update_document` | Test plan/report; markdown limits; guarded update. |
| `toggle_checklist` | Tick only evidence-backed criteria. |
| `update_milestone` | Status/dates/assignees; blocked needs statusNote. |
| `upload_attachment` | Attach allowed files up to limits. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Risk-based coverage: depth proportional to impact/likelihood.
- Include negative and permission tests, not just happy path.
- Separate exploratory findings from scripted test evidence.
- Regression scope should follow changed/blast-radius areas and integrations.
- Record flakes and environment limitations honestly.

## Validation

1. Report says exactly what ran, where, result, evidence source and date.
2. Every ticked criterion maps to evidence.
3. Defects have reproduction/expected/actual/severity/status.
4. Not-covered section prevents false confidence.

## Failure handling

- test environment unavailable — record not run/blocked; do not fabricate.
- report creation pending — do not tick/transition based on unsaved report.
- stale milestone — re-read checklist ids and status.

## Common mistakes

| Bad | Good |
|---|---|
| "All tests pass" without executing | List commands/evidence or say not run. |
| Ticking criteria from code inspection alone when runtime evidence required | Run external test or mark unverified. |
| Marking done before acceptance | Set ready/in_review and wait for authority. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
