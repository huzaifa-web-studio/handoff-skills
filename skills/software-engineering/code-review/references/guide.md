# Code Review — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Review method

1. **Intent:** what should change and what must not?
2. **Surface scan:** files, entry points, migrations, config, tests.
3. **Failure scenarios:** input validation, authz/tenant isolation, nil/empty/oversize, retries/idempotency, concurrency, partial failure, backward compatibility, data loss.
4. **Tests:** do they cover new branches and failure modes? Are they real assertions?
5. **Evidence:** line/function references and reproducible reasoning.

## Finding format

`[severity] file:location — Issue. Scenario: ... Impact: ... Suggested fix: ...`

Questions are not defects until confirmed. Praise/positives optional but keep focus. If external tests were run, quote the result and source; otherwise "not run / not verified".

## Recording in Ultra Handoff

Use an internal doc for detailed findings. A milestone comment can summarize and link the doc. Remember: MCP doesn't create code changes; follow-up fixes are new milestones/tasks expressed as supported records.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
