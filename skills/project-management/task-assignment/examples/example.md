# Example: assign a data migration milestone

**User:** "Assign the migration milestone to whoever is best for Postgres migrations."

1. `get_milestone` `{"projectId":"prj_orbit","milestoneId":"mil_migrate"}` → `assigneeUserIds: []`, `updatedAt` recorded.
2. `suggest_assignees`:
```json
{"projectId":"prj_orbit","skills":["postgresql","database migrations"],"text":"Expand-contract Postgres migration with rollback plan","limit":5}
```
returns `usr_dana` top with reasons (Postgres skill, relevant completed work, one open milestone) and `usr_omar` second.
3. `list_members` confirms both are members and their visible skills; no capacity beyond open counts is known. If the top two are close or the user asked for a recommendation, say: "Dana ranks first for Postgres; availability data is profile-level only and not a capacity guarantee."
4. With explicit authorization, `update_milestone`:
```json
{"projectId":"prj_orbit","milestoneId":"mil_migrate","assigneeUserIds":["usr_dana"],"expectedUpdatedAt":"<from get_milestone>","clientNonce":"assign-migrate-20261215-01"}
```
5. Read back and report only the stored assignment. Do not claim Dana accepted or has capacity, and do not mention anyone who cannot access the project.
