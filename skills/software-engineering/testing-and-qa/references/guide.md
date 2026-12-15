# Testing And Qa — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Test report structure

1. Scope/version/milestone and environment.
2. What was run: commands, data, devices/browsers; who/where if not the agent.
3. Results matrix: criterion → method → result (pass/fail/blocked/not run) → evidence.
4. Defects: severity, steps, expected vs actual, status.
5. Regression/blast radius coverage.
6. Not covered and residual risk.
7. Review hints and readiness recommendation.

## Status guidance

- Verification running → milestone `in_testing`.
- Evidence complete and awaiting human/client → `ready` or `in_review`.
- `blocked` with statusNote when environment/decision blocks verification.
- `done` only after acceptance authority/evidence; MCP cannot grant acceptance.

## Evidence hygiene

Use placeholders for secrets and personal data. Upload screenshots/PDFs only with allowed size/type and required scope. Do not expose tokens in command output.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
