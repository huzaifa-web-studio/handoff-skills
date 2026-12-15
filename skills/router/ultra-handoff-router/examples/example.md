# Routed request: plan a feature and publish the architecture

**User:** "In project Accounts Portal, plan SSO login for the next release and add an architecture diagram. Don't start building yet."

## Routing

1. Call `get_agent_context` → scopes include `read`, `write`; planning mode is `automatic`; content writes may need confirmation.
2. Call `list_projects` with `{"search":"Accounts Portal"}` → exactly one match, `prj_acc`.
3. Load `feature-development-workflow`, then `software-architecture` and `diagram-creation`. Load `project-planning` only for its milestone shape guidance.
4. This is a plan/draft request, not permission to start implementation.

## Reads before writing

```json
{"projectId":"prj_acc","status":"all","pageSize":50}
```
via `list_milestones`, and `get_project` with `{"projectId":"prj_acc"}`. Suppose the project already has SSO work as `mil_old`. The agent updates that milestone's plan instead of creating a duplicate.

## Authoring sequence

- Call `get_diagram_catalog`, `list_diagram_shapes` and `get_diagram_template` with `{"kind":"architecture"}` before diagram input.
- Create the architecture record with `create_document`: `projectId: "prj_acc"`, `title: "SSO login architecture"`, `kind: "reference"`, `visibility: "internal"`, `markdown: "...the proposed flow..."`, `clientNonce: "sso-arch-20261215-01"`.
- If the result says `approval_required` or `pending`, report the document as awaiting approval, not created.
- Only after the diagram shape ids are verified, call `create_diagram`. Use a separate nonce. Do not invent shape ids or claim export support.

## Stop and report

Report: existing milestone found, proposed plan updates, documents/diagrams awaiting approval, and that no code was written. Load `testing-and-qa` or `feature-release-workflow` only when the user moves on to verification or release.
