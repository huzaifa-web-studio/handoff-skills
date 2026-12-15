---
name: deployment-planning
description: >-
  Writes deployment and rollback runbooks for Ultra Handoff milestones: prerequisites, environment key declarations, migrations, exact commands (when verified), smoke checks, rollback and evidence. Use to plan or document deployment outcomes. MCP does not deploy or read infrastructure.
---

# Deployment Planning

A runbook lets a person deploy safely under time pressure. Write exact, ordered, reversible steps with verification and stop conditions. Ultra Handoff stores the plan/evidence; it has no deployment execution or infrastructure tools.

## When to use

- A release/feature needs a deployment runbook or rollout plan.
- A deployment outcome must be recorded honestly.

**Do not use for:** Executing deployment, rollback, server commands, log checks or cloud changes.

## Scope and non-negotiable rules

- Do not invent commands, environment values, URLs or infrastructure state. Mark unverified TBD commands explicitly and require owner confirmation.
- Prerequisites include access, backups, env keys declared in Handoff (values set by people), migrations, feature flags and communication.
- Migrations follow expand–backfill–verify–contract where applicable; rollback must be explicitly tested or labelled untested.
- Smoke checks need observable outcomes. Stop conditions and escalation contacts are roles, not invented phone numbers.
- Project URL fields exist on project update, but do not prove reachability; no health-check tool exists.

## Inputs to establish

1. Target environment, release/version, artifacts/build, owner and window.
2. Environment keys and infrastructure assumptions; migration/feature flag plans.
3. Evidence from tests/staging and rollback rehearsal if any.

## Workflow

1. Read project links via get_project, milestones, linked test docs, env metadata via list_environments/list_environment_keys.
2. Write prerequisites and pre-checks (backup, access, capacity, freeze, env keys set).
3. Sequence: announce → deploy artifact → migrate (if any) → verify → enable flags → smoke → monitor.
4. Define rollback triggers, steps, data implications and verification; label tested/untested.
5. Store runbook as document (kind reference); keep secrets out, use key names. Add deployment milestone checklist items grounded in evidence.
6. After external deployment, only record observed/supplied evidence clearly; never claim commands ran from MCP.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_project` | Read configured dev/staging/production URLs; not health evidence. |
| `list_environments` / `list_environment_keys` | Names, set/unset, restricted; never values. |
| `create_document` / `update_document` | Runbook and deployment report. |
| `get_milestone` / `toggle_checklist` | Deployment acceptance criteria/evidence. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prefer reversible steps and expand-contract over destructive migrations.
- Rollback for data migrations may not be symmetric; state forward-fix/backup restore choice.
- Feature flags can decouple deploy from release; specify owner and cleanup.
- Smoke checks must be concrete and limited to what verifier can actually access.

## Validation

1. Prerequisites and env keys accurate from metadata; no values.
2. Commands marked verified source or TBD owner.
3. Rollback and stop conditions explicit.
4. No claim deployment happened unless external evidence recorded with provenance.

## Failure handling

- env key not set — block prerequisite, ask person to set.
- command unverified — label TBD and assign validation.
- deployment outcome unknown — record unverified not success.

## Common mistakes

| Bad | Good |
|---|---|
| Copying predicted output as observed evidence | Separate expected output from actual reported output. |
| Rollback "redeploy previous" with no data plan | Specify schema/data compatibility or backup restore. |
| Runbook containing credentials | Use env key names. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
