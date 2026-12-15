# Project Documentation Workflow — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Workflow detail

1. **Discover** (docs, milestones, project, diagrams list) → 2. **Plan** coverage table → 3. **Draft** docs with formatting rules and facts → 4. **Diagram** only where a picture answers a question (catalog discovery) → 5. **Link** to milestones → 6. **Review** for audience/accuracy/secrets → 7. **Publish status** means set/confirm visibility and report, not deploy.

Companions: documentation-master routes; technical-documentation shapes; document-formatting syntax; documentation-maintenance merge; documentation-linking relations; documentation-review gate; diagram master/creation for visuals; environment-documentation when documenting keys.

## Coverage example

Small app: Project brief (requirement, shared), Setup guide (internal reference), API reference if external consumers. Add Architecture doc + diagram for multi-service; Test report (internal or shared), Runbook for operations; Release notes at version time; Onboarding note for team.

## Verification

Read back full docs, confirm shared docs contain no internal-only info, verify every intended primary requirement link, and produce a final table: doc, status, visibility, links, pending/unverified.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
