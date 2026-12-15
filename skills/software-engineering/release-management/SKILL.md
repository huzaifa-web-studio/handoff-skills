---
name: release-management
description: >-
  Plans and records a software release in Ultra Handoff: version scope, readiness criteria, test/change evidence, release notes, go/no-go and rollback decision. Use for release planning or closure. MCP cannot build, publish or deploy.
---

# Release Management

A release record connects version label, in-scope milestones, verification evidence, notes and decision. Ultra Handoff versions are labels only; release execution remains external.

## When to use

- A release/version is being planned, reviewed for readiness or closed out.
- Release notes and go/no-go records must be created in Handoff.

**Do not use for:** Executing publishing/deployment (deployment-planning) or claiming shipped status without external evidence.

## Scope and non-negotiable rules

- Version strings are milestone labels; there is no version release object or status field.
- Readiness requires evidence: milestone status/checklists, test reports, open blockers/change requests, migration/rollback plan. Label alone says nothing.
- Never say shipped/released without trustworthy external evidence recorded or supplied.
- Breaking changes/migrations need release notes, communication and change control.
- Release notes are documents (commonly shared as appropriate); internal risk details stay internal.

## Inputs to establish

1. Project, version label, target window and driver.
2. In-scope milestones and their status/evidence from reads.
3. Open bugs/blockers/change requests; deployment/runbook status.

## Workflow

1. Read facets, milestones filtered by version, linked docs, change requests and relevant comments.
2. Check readiness checklist in references/guide.md; list blockers with owners and decisions.
3. Update/create release notes doc from actual merged changes/evidence (not invented tickets).
4. Record go/no-go as a doc/comment with facts and decision owner; if not ready, do not mark done/released.
5. After actual external release, update release record with observed evidence (who/when/what verified), preserve history.
6. Communicate release status appropriately; completion workflow handles handover.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_milestone_facets` / `list_milestones` | Version membership. |
| `get_milestone` / `get_document` | Readiness evidence and linked test docs. |
| `create_document` / `update_document` | Release notes, go/no-go record. |
| `update_milestone` | Correct labels/status only with evidence and authority; done not from label. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Go/no-go criteria: all in-scope acceptance evidenced, no open critical/high defects without accepted risk, migration/rollback tested, support/handover ready, communications prepared.
- Classify changes: breaking, migration required, known issues, rollback implications.
- A conditional release needs named risk owner and expiry/monitoring; never hide it.
- Do not mark milestone done just because release planned.

## Validation

1. Version scope matches reads; readiness stated with evidence and gaps.
2. Release notes accurate and audience-safe.
3. No claim of deployment/release without external evidence; decision owner identified.

## Failure handling

- evidence missing — call not ready/unknown.
- deploy evidence unverified — describe as supplied/unverified.
- pending approval — release doc not saved.

## Common mistakes

| Bad | Good |
|---|---|
| "All milestones done, so released" | Distinguish done milestones from external deployment evidence. |
| Release notes with invented ticket numbers | Only summarize verified changes provided. |
| Hiding known critical issue | List under known issues/risk with decision owner. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
