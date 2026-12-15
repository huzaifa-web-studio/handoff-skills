# Example: record files changed for notification preferences

**Context:** The agent implemented notification preferences in milestone `mil_prefs` of project `prj_orbit`. External git status showed four files changed. The work is complete; before its final reply it records the files.

1. Milestone already confirmed as `prj_orbit` / `mil_prefs`. Files actually changed:
   - `apps/api/src/routes/preferences.ts` (modified)
   - `apps/api/src/routes/preferences.test.ts` (added)
   - `apps/web/src/routes/settings/notifications.tsx` (added)
   - `docs/notifications.md` (modified)
2. Group by shared reason, not folder. One coherent feature reason works; if the docs change had a distinct reason, it could be its own group. Write plain sentences with no function names or line numbers.
3. Call `record_milestone_file_changes`:

```json
{
  "projectId": "prj_orbit",
  "milestoneId": "mil_prefs",
  "mode": "append",
  "groups": [
    {
      "reason": "Let customers choose which notification updates they receive",
      "files": [
        {"path": "apps/api/src/routes/preferences.ts", "changeType": "modified", "summary": "Saves each customer’s notification choices and rejects unsupported channels."},
        {"path": "apps/api/src/routes/preferences.test.ts", "changeType": "added", "summary": "Checks that valid choices are saved and invalid channels receive a clear error."},
        {"path": "apps/web/src/routes/settings/notifications.tsx", "changeType": "added", "summary": "Adds a settings page where customers turn email, SMS or in-app updates on or off."},
        {"path": "docs/notifications.md", "changeType": "modified", "summary": "Explains the new customer settings and which channels are available."}
      ]
    }
  ],
  "clientNonce": "orbit-files-prefs-20261215-01"
}
```
4. If the result reports executed, say the staff-only file-change report was recorded for milestone `mil_prefs`. If it reports `approval_required` or `pending`, say it awaits the person’s approval and do not claim it is saved. If `throttled`, wait `retryAfterMs` and retry the identical payload with the same nonce.
5. There is no MCP reader for this record; do not claim you opened the Files changed tab. A person can confirm the display in Handoff.

**Never:** include `preferences.ts:42` or `updatePreferences()` in a summary, say "refactored DTOs", or group only by `src/api` and `src/web`.

**Clear case:** If the user explicitly says "clear the Files changed record for mil_prefs", call with `"mode": "replace", "groups": []` and a new nonce after confirming the destructive effect. It clears only that milestone record and cannot be read back through MCP.
