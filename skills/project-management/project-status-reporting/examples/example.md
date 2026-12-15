# Example: weekly status for Project Orbit

**User:** "Where are we on Orbit this week? Include time if available."

1. `get_agent_context` → read scope. `list_milestone_facets` → versions 1.4, phase 2 in focus. `get_milestone_board` with `{"projectId":"prj_orbit","versions":["1.4"],"columnLimit":50}` returns exact totals: done 2, in_testing 1, ready 1, blocked 1, todo 2; check capped flags.
2. `get_milestone` on in_testing/ready/blocked items: CSV import has checklist 2/3 checked and a linked test doc `doc_csv_test`; Preferences UI ready; SMS reminders blocked with statusNote "provider account not connected".
3. `get_project_time` with `{"projectId":"prj_orbit","from":"2026-12-08T00:00:00.000Z","to":"2026-12-15T00:00:00.000Z"}` returns tracked seconds and estimate. Use only if the caller may see it; note "tracked actuals".
4. Report:
   - **Delivered:** 2 of 7 milestones done in 1.4.
   - **Awaiting review:** Preferences UI (ready).
   - **In testing:** CSV import, checklist 2/3; one criterion lacks evidence.
   - **Blocked:** SMS reminders — provider account not connected; needs admin action before credentials are set in Handoff.
   - **Not started:** 2 milestones; dependency on CSV import for reporting export.
   - **Gaps:** external deployment not performed; time figures are tracked actuals for this range.
5. Do not send anything to clients until the user approves the client-safe version. The report is read-only.

If a board call is paged/capped, read exact rows with `list_milestones` filters before giving counts. If time returns forbidden, say it was unavailable rather than estimating.
