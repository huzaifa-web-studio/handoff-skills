# Skill discovery when installation is partial

Skills are installed independently. A workflow can name a companion skill that is not installed. When that happens:

1. Continue with the workflow rules already in front of you.
2. Tell the user which companion skill would add depth and how to install it (for example `npx skills add huzaifa-web-studio/handoff-skills --skill document-formatting`).
3. Never claim a missing skill's guidance was followed.

## Loading order

1. `ultra-handoff-router` for a cross-category request.
2. One workflow skill, if the request is end-to-end delivery work.
3. At most two specialist skills for the step being executed now.
4. Load another specialist only when the next step actually needs it.

## Capability requirements

| Skill kind | Usual scopes |
|---|---|
| Read/review/report | `read` |
| Documents, comments, messages, milestones, diagrams | `read` + `write`; diagram planning mode may also need confirmation |
| Uploads embedded in content | `read` + `write` + `attach` |
| Formal change-request decisions | the decision tool's commitment flow; `approve` alone never bypasses confirmation |
| Environment structure | `write` plus project admin/owner role for creating environments |

`get_agent_context` is authoritative: scopes, project capabilities and per-group modes can reduce what is listed here.

## When no specialized skill applies

Use the generic operating rules: read first, select the narrowest registered tool, confirm consequential changes, verify the result, and report limitations. Do not force a documentation, diagram or planning workflow onto a simple lookup.
