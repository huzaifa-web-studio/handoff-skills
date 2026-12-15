---
name: technical-decision-workflow
description: >-
  Runs a technical decision end to end in Ultra Handoff: frame the decision, compare options and tradeoffs, record the decision, communicate it and create follow-up work or a change request when scope shifts. Use for architecture/tooling/process decisions.
---

# Technical Decision Workflow

Compose software-architecture, decision-management, documentation-master, project-planning and project-communication only as needed. Ultra Handoff has no ADR entity; store decision records as documents (kind reference/note) and formal scope changes as change requests.

## When to use

- A choice between technical approaches needs structured analysis and a durable record.
- An approved decision must be communicated and turned into milestones/docs.

**Do not use for:** Trivial reversible choices with no lasting consequence, or formal client scope change alone (decision-management still applies).

## Scope and non-negotiable rules

- Gather context/drivers and constraints first; do not present a preference as an objective fact.
- Record status honestly: proposed vs accepted. Only an authorized decision-maker can accept; a tool result or supplied confirmed decision is evidence.
- A decision that changes agreed scope/plan requires a change request and its real confirmation flow; never self-approve.
- No delete; supersede decisions with a new dated record linking the old.
- Communicate affected teams with clear follow-up owners; MCP cannot assign tasks per action — use milestones/checklists.

## Inputs to establish

1. Decision question in one sentence, decision owner/authority and expected timing.
2. Drivers: requirements, non-functional constraints, cost, security, operability.
3. Options (including do nothing/status quo if real) and evidence.
4. Project/milestone context and existing related decisions/docs.

## Workflow

1. Read relevant docs, milestones, existing decisions via list_documents/get_document.
2. Frame decision and constraints; separate must-haves from preferences.
3. Compare options against criteria; list evidence, assumptions, unknowns and reversible/irreversible impacts.
4. Recommend option with conditions and dissent/open questions. Confirm decision authority; label proposed until accepted.
5. Create/update decision doc; if scope changes, draft/create change request and wait for actual decision result before updating scope.
6. Communicate via comment/message/doc, then create follow-up milestones/checklists/docs as needed. Verify reads.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_document` / `list_documents` | Context and prior decisions. |
| `create_document` / `update_document` | Decision record content. |
| `create_change_request` / `decide_change_request` | Formal scope delta; decision commitment by person. |
| `create_milestone` / `update_milestone` | Follow-up work and acceptance checks. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prefer reversible decisions made quickly; spend more on one-way doors.
- Document options not chosen and why; future readers need the constraint context.
- Architecture decisions may include a diagram; call catalog/template before diagram writes.
- If evidence is insufficient for selection, recommend a discovery/spike rather than forcing a choice.

## Validation

1. Decision doc includes context, drivers, options, tradeoffs, chosen outcome/status, consequences, follow-ups, owner/date.
2. No unapproved scope reflected in milestones.
3. Follow-up work exists and is linked for accepted decisions.
4. Communication reaches right audience without leaking internal detail.

## Failure handling

- owner undecided — leave proposed and ask.
- CR pending — decision not yet effective for scope; don’t implement.
- doc write pending — report record pending; can share analysis in chat.

## Common mistakes

| Bad | Good |
|---|---|
| Presenting only one option as obvious | Show genuine alternatives and criteria. |
| Marking "accepted" because user nodded in chat but formal CR needs confirmation | Distinguish informal preference, formal record and commitment tool. |
| Ending with no follow-up owner | Create milestone/checklist or link existing work. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
