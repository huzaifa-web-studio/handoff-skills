# Deployment Planning — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Runbook template

1. **Release identity:** version, artifact/commit, window, deploy owner, rollback owner.
2. **Prerequisites:** access, backups, env keys (`list_environment_keys`), migrations, flags, freeze, communication.
3. **Pre-checks:** commands/observations and expected results.
4. **Deploy steps:** exact ordered actions; source/owner for each unverified command.
5. **Migration:** expand/backfill/verify; timing and locks.
6. **Smoke checks:** critical user paths/health checks with expected outcomes.
7. **Monitoring window:** what to watch, thresholds and who decides rollback.
8. **Rollback:** triggers, steps, data/schema implications, verification; mark rehearsal status.
9. **Post-deploy:** flag cleanup, report location, docs update.

## Honest evidence

Record only: command/output observed by the agent in an external environment, or reported by a named person at a time. Label second-hand evidence as supplied. MCP can show URLs but not test them. Rollback that was not rehearsed is marked untested with risk.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
