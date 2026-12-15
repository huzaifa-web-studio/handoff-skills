# Project Version Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Version lifecycle without a version object

1. **Plan:** choose label; write version plan doc (scope, risks, target window, owner).
2. **Scope:** set `version` on selected milestones. Verify filter results.
3. **Readiness:** use testing/QA evidence, change-request status, open blockers. Version label is not readiness.
4. **Release record:** create/update release notes and go/no-go doc; record actual external deployment outcome only from reliable input.
5. **Post-release:** keep label for history. Do not clear unless correcting an error; labels on done milestones remain historical.

## Naming consistency

Use one style per project (semver preferred if software versions matter). `list_milestone_facets` is authoritative. If multiple styles exist, flag them and propose a mapping in the version plan before mass renaming. Version string max 64; empty/null semantics on update follow tool schema (null clears). No version entity status/date/delete tool exists.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
