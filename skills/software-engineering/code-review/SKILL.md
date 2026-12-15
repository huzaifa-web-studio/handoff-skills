---
name: code-review
description: >-
  Conducts evidence-based code review: correctness, security, performance, maintainability, tests and compatibility, with severity and actionable findings recorded in Ultra Handoff. Use when reviewing a diff/patch/PR or planning a review. MCP cannot read repositories or diffs.
---

# Code Review

Review what is actually provided. Findings need location, evidence, impact and suggested fix; separate correctness/security blockers from style preferences. Ultra Handoff stores the review record, not the source control review.

## When to use

- A user provides a diff, patch, PR description or code context for review.
- A milestone needs planned/recorded review findings and follow-up criteria.

**Do not use for:** Reviewing code you have not seen or claiming CI/tests passed without evidence.

## Scope and non-negotiable rules

- If the diff/code is not provided or accessible, ask for it; never infer code quality from titles or filenames.
- No repository, git, CI or test execution tools exist in MCP. Do not claim checks ran.
- Report findings to the user first; write them to a document or comment only when useful and authorized. Shared docs are client-visible — keep internal security details out of shared content unless approved.
- Distinguish confirmed bugs from questions/suggestions; cite line/function evidence.

## Inputs to establish

1. The actual diff/patch and surrounding context, intended behaviour, tests/CI results if already run externally.
2. Project/milestone context and audience for the record.

## Workflow

1. Read the code/diff supplied. If missing, ask for it or the specific files.
2. Restate intent and constraints; identify changed behaviours and risk areas.
3. Check correctness, edge cases, error handling, auth/tenant boundaries, input validation, concurrency, migrations, secrets, performance, tests, API compatibility.
4. Classify findings: blocker / should-fix / question / nit; include evidence and concrete fix.
5. Note what could not be verified (untested paths, missing context).
6. On request record summary/findings in a document or milestone comment, with links; do not alter code via Handoff tools.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `create_document` / `update_document` | Store thorough internal review or test-note doc; kind reference/note. |
| `create_comment` | Concise findings/decision on milestone; own comments editable. |
| `get_milestone` / `link_document` | Tie review evidence to acceptance and verify. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Blocker: exploitable auth/data loss/crash likely in normal use. Should-fix: correctness bug in edge case, missing tests for risky change. Question: uncertain intent. Nit: style, non-blocking.
- Only report an issue when you can describe a concrete failing scenario, not speculative preference.
- Check removed validation/auth rather than only added lines.
- For large diffs, state coverage and unread files.

## Validation

1. Each finding has severity, location, scenario/impact and suggested change.
2. No claims of running tests/CI without external evidence.
3. Review states what was read and what was not.
4. Recorded doc/comment accurately reflects findings and audience.

## Failure handling

- code missing — stop and request it.
- write pending — report record pending.
- unclear intent — ask before flagging preference as bug.

## Common mistakes

| Bad | Good |
|---|---|
| "Looks good" after reading PR title | Review actual diff or state you cannot. |
| Blocking on formatting only | Separate nits; focus on bugs/security. |
| Publishing internal vulnerability details to shared docs | Keep internal or redact. |

## Recording file changes after fixes

When a review leads to actual file edits for a milestone, use the `file-change-recording` skill to record the staff-only Files changed summary with `record_milestone_file_changes` before the final reply: group files by shared plain-language reason and avoid code, function names and line numbers. The review findings document and the file-change report are separate records; the tool cannot read the saved Files changed tab back. Do not record files for an unperformed fix.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
