# Example: close the Orbit notification project

**User:** "We're done. Close out Orbit and hand it over."

1. `get_project` and `list_milestone_board` for `prj_orbit`; `list_milestones` status all. 10 milestones: 8 done, one ready (CSV import awaiting client acceptance), one blocked (SMS reminders waiting on provider decision). "Done" is not fully supported.
2. `get_milestone` on done items checks checklist/test docs; one has no verification evidence and is flagged. `list_documents` shows architecture, setup and test records scattered; no handover overview. `list_environment_keys` gives production key names and restricted flags; values are never read.
3. Ask the user/decision owner about the ready item and blocked SMS: accept as follow-up, defer with owner, or leave open. Do not decide for them.
4. Create/update a handover package via `create_document` (internal overview/ops; client-safe overview if approved) with docs index, architecture link, setup, env key owner table, verification summary, known limitations and follow-up milestones. Load documentation-review; keep secret/internal details out of shared docs. Link docs where helpful with `link_document`.
5. Mark only evidence-backed milestones done using `update_milestone` with expectedUpdatedAt and authority. Keep blocked/open statuses accurate; create follow-up milestones if requested.
6. Send final handover communication via approved channel/comment. **Ask explicitly:** "Do you want me to archive the project? It becomes read-only and can be restored." Only after yes call `archive_project` with nonce. Verify with `get_project` or list. If the user only said "close out", treat as completion/communication, not automatic archive.
7. Explain external steps MCP cannot do (export, ownership transfer, member access, billing, revoking secret values). Report what remains and who owns it.
