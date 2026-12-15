# Example: documentation refresh before a client handover

**User:** "Get the Orbit docs ready for client handover."

1. `list_documents` pageSize 50 returns 9 docs; two titled "Setup" overlap. `get_document` finds one authoritative setup guide and one old draft. `get_milestone` links show test report not linked to version 1.4.
2. Propose: update setup guide (internal), create architecture overview (internal reference + diagram), create client-safe release notes and onboarding guide (shared), keep the old draft internal and unlinked (no delete). User approves plan.
3. Load technical-documentation, documentation-review and diagram-creation. For diagram: call `get_diagram_catalog`, list shapes/template, then `create_diagram` with verified shapes. If diagram result is pending approval, mark it pending and don't link it as present.
4. Create/update docs with separate nonces. For updates, read latest, merge, pass expectedUpdatedAt. For shared docs, run review checklist: no secrets/internal hostnames, prerequisites, verification steps.
5. Link requirement/spec/test/runbook docs using `link_document`; do not make test report primary. Read back `get_document` and `get_milestone`. Report table including any approval_required or unverified commands. No claims of PDF export.
