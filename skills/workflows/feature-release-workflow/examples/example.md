# Example: release version 1.4 of Orbit

**User:** "Ship 1.4 tomorrow. Everything looks done."

1. `list_milestone_facets` and `list_milestones` version 1.4 status all → 6 done, 1 ready, 1 blocked. Read `get_milestone` for ready/blocked and linked docs. The ready milestone lacks a test document; blocked SMS has no accepted removal from scope. `list_change_requests` shows none. So "everything done" is not supported.
2. Read test docs via `get_document` for done milestones; some have evidence, one has not-covered items relevant to release. `list_environment_keys` shows production `SMS_API_KEY` unset; values never requested.
3. Freeze scope: propose moving SMS to 1.5 only via a change request/decision; don't silently drop its criterion. Create internal readiness record via `create_document` with evidence table: **No-go tomorrow** until CSV test evidence is provided, SMS scope decided, and rollback step confirmed.
4. Draft release notes and runbook only from confirmed merged changes; mark command steps whose source is unverified as TBD. Run review; keep internal risk notes out of shared notes.
5. If later the decision owner supplies go decision and external deployment evidence: update readiness record with "Released" date, source of evidence (who reported/observed), smoke results and incidents. Tick criteria only with evidence; do not mark blocked SMS done. Update communications. If asked to deploy, explain MCP cannot.
