---
name: bug-investigation
description: >-
  Investigates software defects methodically: capture symptoms, reproduce, gather evidence, form and test hypotheses, identify cause and define fix/verification. Use for bug analysis and recording findings in Ultra Handoff. MCP has no logs, repo or runtime access.
---

# Bug Investigation

Separate observations from hypotheses. You can reason from evidence the user provides or an external environment you actually access; you cannot pull logs or execute code through Ultra Handoff MCP.

## When to use

- A bug must be triaged, reproduced, diagnosed or documented for a fix.
- A vague defect report needs structured evidence and next actions.

**Do not use for:** Claiming to have inspected logs/code/database via MCP or applying fixes through Handoff tools.

## Scope and non-negotiable rules

- Do not claim a reproduction, log line, stack trace or test result that was not observed or provided.
- State what evidence is missing and what single experiment would discriminate between hypotheses.
- Classify bug severity/impact and whether it is a regression; look for similar cases.
- Scope changes (workaround/new requirement) go through change requests; investigation findings go in an internal doc/comment.
- Never paste secrets or personal data from logs into records.

## Inputs to establish

1. Symptom, expected vs actual, environment/version, timing/frequency and user impact.
2. Available evidence: logs, stack traces, steps, recent changes.
3. Project/milestone context and access to any external tools.

## Workflow

1. Read milestone/context and existing docs/comments for related issues/decisions.
2. Write a concise problem statement and unknown gaps. Ask only questions needed to reproduce or discriminate.
3. List hypotheses ordered by likelihood/cost to test; specify evidence for each.
4. Analyse provided evidence; if tools exist externally, run/read and record exact observations; otherwise mark experiments not run.
5. Conclude cause only when evidence supports it; distinguish probable from confirmed.
6. Define minimal fix, tests, regression risk and verification. Record findings internally; create/update milestone/checklist work only as appropriate; raise change request for scope shift.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone` / `list_comments` / `get_document` | Context, related decisions, previous reports. |
| `create_document` | Bug investigation report internal reference/note or test. |
| `create_comment` | Triage/status update with evidence and owner. |
| `create_change_request` | If fix expands scope/materially changes plan. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Severity vs priority: severity is impact; priority is scheduling decision by owner.
- A workaround is not a root-cause fix; record both.
- One change at a time in experiments; note environment differences.
- If no reproduction, say so and list data needed rather than guessing.

## Validation

1. Report has observed facts, hypotheses, discriminating evidence, status and next step.
2. No unsupported root cause claims.
3. Fix acceptance includes a regression test and verification criterion.
4. No secrets in the record.

## Failure handling

- no evidence — request specific artifacts or plan.
- external tool fails — record limitation and untested hypothesis.
- scope expands — raise CR before updating milestone scope.

## Common mistakes

| Bad | Good |
|---|---|
| Jumping from symptom to a guessed root cause | List hypotheses and evidence needed. |
| "Fixed" after changing code but no regression test | Define test and verify externally. |
| Pasting full log with credentials | Redact and cite only necessary lines. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
