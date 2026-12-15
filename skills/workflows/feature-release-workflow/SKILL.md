---
name: feature-release-workflow
description: >-
  Orchestrates a feature release in Ultra Handoff from scope freeze through evidence review, release docs, deployment runbook, communication, go/no-go and post-release record. Use when shipping a planned version/feature. MCP cannot deploy or verify runtime itself.
---

# Feature Release Workflow

Compose release-management, deployment-planning, testing-and-qa, documentation-master, project-communication, environment-* and change-management skills only as needed. Handoff versions are labels; releases are records plus external execution.

## When to use

- A tested feature/version is approaching release.
- Release scope, readiness, docs and communication need coordination.

**Do not use for:** Implementing/deploying or preparing an early-stage feature plan (use feature-development-workflow).

## Scope and non-negotiable rules

- Readiness is evidence-based: milestone status/checklists, linked test evidence, open blockers, CRs, migration/rollback, env key metadata. A label/done status alone is insufficient.
- MCP never deploys, runs smoke checks or reads infra. Record external evidence with provenance (observed by agent externally or supplied by named source/time); mark unverified otherwise.
- Freeze scope explicitly: new requests during freeze go through change requests, not silent absorption.
- No secret values in runbooks/reports; only env key names and placeholders.
- Only mark milestones done or release record shipped with evidence and authority. Shared docs are client-visible.

## Inputs to establish

1. Project, version/feature scope, target window and release/deploy owners.
2. Milestone ids with version label, linked test/runbook docs, env metadata, open CRs/blockers.
3. Actual external deployment/test evidence if any.

## Workflow

1. Read project, facets, milestones filtered by version, linked documents, open CRs and unresolved comments.
2. Confirm/freeze scope and release criteria with user; move out-of-scope additions to CRs.
3. Verify evidence: each acceptance criterion, test report gaps, migration/rollback and env key status. Create/update release readiness record (internal) with no-go/conditional/go recommendation.
4. Ensure release notes and deployment runbook exist and are accurate; run documentation review for shared docs.
5. Communicate status/readiness to appropriate audiences; do not promise deploy date unsupported by evidence. Obtain go/no-go authorization.
6. If external deployment happens, record observed/supplied outcome, smoke verification, rollback status and follow-ups. Update milestones only per evidence/authority; close with handover/communication and archive nothing unless explicitly requested later.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_milestones` / `get_milestone` / `list_documents` | Readiness facts; read linked docs fully. |
| `list_change_requests` | Open scope decisions. |
| `list_environments` / `list_environment_keys` | Metadata only for prerequisites. |
| `create_document` / `update_document` | Release readiness, notes, runbook, report. |
| `create_comment` / `send_message` | Audience-appropriate updates. |
| `update_milestone` / `toggle_checklist` | Only evidence/authority-backed statuses. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Define go/no-go rule up front (all scope verified, blockers/risk accepted, runbook/rollback, support ready).
- Separate deploy from release with feature flags if evidence supports; name flag owner/cleanup.
- Ready but not released is a valid state; report honestly.
- Post-release verification is part of release, not assumed.

## Validation

1. Version scope and statuses verified from reads.
2. Readiness record lists evidence, gaps, conditions and decision owner.
3. Release notes/runbook reviewed; no secrets or client-unsafe details.
4. External deploy evidence provenance clear; no false "shipped".

## Failure handling

- write pending approval — release docs pending; do not proceed as if saved.
- evidence missing — no-go/unknown.
- deployment outcome unverified — report unverified, request verification.
- reader denied docs — report gap.

## Common mistakes

| Bad | Good |
|---|---|
| "All milestones done, ship it" | Check test/rollback/env evidence and decision owner. |
| Release notes invented from titles | Summarize confirmed changes only. |
| Posting deploy success without observed/supplied evidence | Record provenance or mark unverified. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
