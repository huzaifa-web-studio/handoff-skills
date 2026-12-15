# Bug Investigation — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Investigation loop

1. **Observe:** expected vs actual, environment, frequency, affected users/data.
2. **Reproduce:** exact steps/input; if impossible, note conditions and confidence.
3. **Localize:** when did it start, which layer/component, what changed recently.
4. **Hypothesize:** 2–4 causes; for each, what evidence would confirm/reject?
5. **Test:** one discriminating check at a time in external environment or from supplied evidence.
6. **Cause:** confirmed vs probable with evidence.
7. **Fix/verify:** minimal change, tests, regression scope, rollout/rollback, follow-up prevention.
8. **Record:** internal investigation doc/comment; update milestone criteria only with evidence.

## Severity guide

- Critical: data loss/security breach/core outage with no workaround.
- High: major function broken for many users, workaround costly/absent.
- Medium: limited-impact defect with workaround.
- Low: cosmetic/minor inconvenience.

Severity describes impact; the owner decides priority. A fix may require a change request if it adds scope. MCP cannot apply or deploy the fix.

## Log hygiene

Redact tokens, cookies, emails and personal data. Never paste actual secrets into a report or comment. Reference log location/line and relevant sanitized excerpt.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
