# Project Planning — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Planning algorithm

1. **Outcome:** what usable result does the project/feature deliver?
2. **Workstreams:** foundations, data/backend, UI/experience, integrations, quality, deployment/handover.
3. **Milestones:** combine into independently verifiable outcomes; avoid layer-only splitting when outcomes cut across layers.
4. **Acceptance:** 3–7 checklist lines in milestone markdown (`- [ ] ...`), each observable.
5. **Phases:** meaningful stages with numeric labels; document phase goal/exit criteria in a project doc if more than a label is needed.
6. **Versions:** consistent release labels only where a release is real.
7. **Dependencies:** name predecessor milestone/outcome in each dependent milestone description.
8. **Owners:** only from actual members/rankings; record uncertainty about availability/skills.
9. **Risks:** record mitigations/owners; raise change requests when scope shifts.

## Honest limits

No task/subtask entity, dependency graph, phase/version/sprint object, capacity/velocity or automatic scheduling exists. Use text conventions and clear labels. Estimates are minutes on milestones, not commitments. The board does not enforce dependencies.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
