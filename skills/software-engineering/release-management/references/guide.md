# Release Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Readiness checklist

- [ ] Version scope confirmed from milestone reads; no stray/unknown labels.
- [ ] In-scope acceptance criteria evidenced; test report linked.
- [ ] No open blocker/change request contradicts release scope.
- [ ] Critical/high defects closed or risk explicitly accepted by owner.
- [ ] Migration/backfill and rollback tested where applicable.
- [ ] Release notes include changes, breaking/migration steps, known issues.
- [ ] Support/on-call/runbook and post-release verification ready.
- [ ] External deployment owner/time confirmed.
- [ ] Communication prepared for relevant audiences.

## Record structure

Release doc may be shared for client-safe notes; keep internal go/no-go and risk acceptance separate if sensitive. A release record states: version, scope, evidence links, decision (go / conditional / no-go), conditions/owner, actual external outcome if observed, verification after release and rollback status.

## Limits

No tag creation, artifact publish, deployment, environment inspection or approval tool dedicated to releases. `decide_change_request` is for change requests only. Deployment runbook is documented via deployment-planning; actual execution/evidence is external.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
