---
name: project-version-management
description: >-
  Manages Ultra Handoff release version labels consistently: scopes milestones to versions, documents version plans and release notes, and verifies version membership without claiming a version entity or deployed release. Use when asked to plan versions/releases.
---

# Project Version Management

A version is a string label (≤64 chars) on milestones, with existing values discoverable via list_milestone_facets. There is no version object, release date field, status or deploy hook. Release management lives in documents, milestones and actual external evidence.

## When to use

- Milestones need grouping under a release version label.
- Version scope or release notes must be documented/updated.

**Do not use for:** Executing deployment (deployment-planning) or claiming a version was released from a label alone.

## Scope and non-negotiable rules

- Read existing version labels first; keep one consistent scheme (semver, date, release train) and do not silently rename history.
- Version label is planning metadata, not proof of release. Verify shipped status through explicit evidence and milestone statuses.
- Changing many milestones is individual update_milestone writes with expectedUpdatedAt and full content preservation; no bulk operation.
- Version planning, release notes and go/no-go records belong in documents/comments; formal scope changes go through change requests.
- No version delete; clearing is possible with update_milestone version:null only when intended.

## Inputs to establish

1. Project id and existing versions from list_milestone_facets.
2. Milestones and their status/phase/date; intended release content and actual evidence.
3. Version naming convention already in use.

## Workflow

1. Read facets and candidate milestones.
2. Choose/confirm label and scope; check dates/status against readiness criteria.
3. Create/update a version plan doc with included/excluded milestones, notes, risks and owner.
4. If authorized, set version on each selected milestone with fresh reads and nonces; preserve descriptions/assignees/tags.
5. For release notes/readiness use documentation/release skills; label evidence as verified vs not shipped.
6. Verify via list_milestones filter versions.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_milestone_facets` | Existing version labels. |
| `update_milestone` / `create_milestone` | Set version string; update replaces whole description only if sent. |
| `list_milestones` | Filter by versions to verify scope. |
| `create_document` / `update_document` | Version plan/release notes. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- A version groups a coherent set of milestones intended for the same release; do not create empty versions.
- Use phases for delivery stage and versions for release identity; do not conflate.
- If labels drift (1.4, v1.4, 1.4.0), propose normalization with migration of each milestone after confirmation; keep an explicit mapping.
- Whether a milestone is done is not the same as deployed; release evidence is external and must be recorded honestly.

## Validation

1. Every intended milestone carries the confirmed label; excluded ones do not.
2. Version plan/release notes accurate and linked; no claim deployment occurred without evidence.
3. Consistent naming and no accidental version clearing.

## Failure handling

- facet not updated — verify and report; do not assume caching.
- partial update — list grouped membership precisely.
- pending approval — mark milestone as not yet in version.

## Common mistakes

| Bad | Good |
|---|---|
| Saying version 1.4 is released because label exists | Distinguish planned, verified and externally released. |
| Renaming labels en masse without confirmation | Propose normalization plan and update individually. |
| Treating version as sprint | Keep release identity separate from iteration convention. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
