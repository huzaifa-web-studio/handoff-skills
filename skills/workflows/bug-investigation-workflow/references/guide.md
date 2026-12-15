# Bug Investigation Workflow — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## End-to-end sequence

1. **Intake** — read/search, dedupe, capture symptom/evidence.
2. **Triage** — severity, affected area, owner, whether existing milestone or new.
3. **Investigate doc** — facts, hypotheses, experiments not run, cause/confidence.
4. **Fix plan** — milestone/checklist + regression tests + rollout; change request if scope expands.
5. **External fix** — code/repo work outside MCP.
6. **Verify** — test report with evidence, known limitations; tick criteria only with evidence.
7. **Communicate/close** — comment/doc, status per authority, release note if user-facing.

## Scaffold

Use internal docs for investigation details containing stack traces; redact secrets/personal data. Client updates should be outcome-focused: impact, current status, workaround, next update. Never imply a fix is deployed while only planned.

## Partial failure

If investigation doc succeeds and milestone creation pends, report that split clearly. Don't create duplicate on retry. If a read fails later, state which record could not be verified.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
