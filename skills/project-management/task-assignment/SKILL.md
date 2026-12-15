---
name: task-assignment
description: >-
  Assigns Ultra Handoff milestones to suitable existing team members using list_members and suggest_assignees evidence. Use when choosing an owner, rebalancing work or explaining why someone should be assigned — without inventing skills, availability or capacity.
---

# Task Assignment

Assignment is a write on milestone.assigneeUserIds. Evidence comes from list_members and suggest_assignees; MCP exposes limited skills/availability/open milestone counts and never emails, rates or contacts.

## When to use

- A milestone needs an owner or an existing assignment should change.
- You must compare candidates for work using visible profile, skills and workload evidence.

**Do not use for:** Inviting members, changing roles or inventing capacities (not MCP capabilities).

## Scope and non-negotiable rules

- Call suggest_assignees first when unsure; use list_members/get_project to confirm members and roles.
- Do not infer skills, seniority, availability or timezone from names, avatars or absence of data. Treat profile data as possibly stale and say so.
- An assignment is not a capacity guarantee. No capacity hours/workload modeling tool exists; open milestone counts and availability strings are signals only.
- update_milestone.assigneeUserIds replaces the entire set; read current assignees and send the complete intended set.
- Only assign members who exist and can access the project; mention does not grant access. If information is insufficient, ask.

## Inputs to establish

1. Project id, milestone id and required work skills/context.
2. Current assignees and updatedAt from get_milestone.
3. Available member data and suggest_assignees rankings/reasons.
4. User constraints (must be X, keep current owner, etc.).

## Workflow

1. get_agent_context; confirm write.
2. get_milestone to read current assigneeUserIds.
3. suggest_assignees with skills/text/limit; read ranked ids and reasons.
4. Cross-check list_members for visible roles/skills and get_project for membership.
5. Form a recommendation with evidence and uncertainty; ask before assigning when user did not clearly authorize.
6. Update via update_milestone with full current set (existing + new), fresh nonce and expectedUpdatedAt; verify get_milestone.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `suggest_assignees` | Ranked project members with reasons; limited to skills caller may see; no rates/contacts. |
| `list_members` | Directory info incl. display name, role, position, seniority, availability, top skills, open milestone count. |
| `update_milestone` | assigneeUserIds replaces entire set; expectedUpdatedAt. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prefer strongest relevant skill evidence + reasonable open workload. Do not equate availability "available" with unlimited capacity.
- If candidates are close, present tradeoff and ask, especially for client-facing or critical work.
- Keep at least one accountable owner; multiple assignees are allowed (array up to 50).
- Unassigned is honest when evidence is missing. State what info would resolve it.

## Validation

1. Final assignees match authorized request and full set preserved.
2. Recommendation cites member ids and visible reasons, not invented qualifications.
3. No claim of guaranteed capacity or accepted work beyond stored assignment.

## Failure handling

- no candidates / no skill data — report and ask; do not assign arbitrarily.
- update pending approval — report not yet assigned.
- stale — re-read current assignees and recompute full set.

## Common mistakes

| Bad | Good |
|---|---|
| Assigning because someone is "probably free" | Cite actual availability/open count or leave unassigned. |
| Replacing existing assignees accidentally | Send complete intended set. |
| Treating suggestion rank as certainty | Explain reasons and uncertainties. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
