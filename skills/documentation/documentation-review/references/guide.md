# Documentation Review — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Review rubric

| Dimension | Pass question | Severity if failed |
|---|---|---|
| Audience/visibility | Can the intended reader see it, and is nothing over-exposed? | blocker |
| Accuracy | Are claims consistent with evidence and records? | blocker for unsafe/incorrect; should-fix otherwise |
| Completeness | Can the reader act without missing prerequisites or outcomes? | blocker for runbooks; should-fix otherwise |
| Structure | Are goals, steps/contract, verification and troubleshooting findable? | suggestion/should-fix |
| Freshness | Is there a date/owner and are known changes reflected? | should-fix |
| Safety | Any secret value, unsafe command or unlabelled destructive action? | blocker |
| Links/relations | Are milestone and doc references valid and appropriate? | should-fix |

## Output format

Findings first, ordered by severity, with location, problem, why it matters, recommended change. Then a short coverage summary and questions. Do not bury blockers in prose.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
