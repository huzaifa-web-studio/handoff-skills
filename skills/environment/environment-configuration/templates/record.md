# Environment configuration record

## Project and intent

- **Project:** <name> (`prj_...`)
- **Question:** <set up environments / check parity / plan>
- **Confirmed real runtime places:** <local / preview / staging host / production host>
- **Deliberately absent:** <e.g. "No Staging host exists; Staging not created.">

## Environment plan

| Position | Name | Purpose / description | Exists? | Action | Result |
| --- | --- | --- | --- | --- | --- |
| 0 | Development | Local and branch previews | yes (`env_dev`) | none | — |
| 1 | Staging | Client review; test keys | no | `create_environment`, nonce `env-create-staging-01` | executed / pending |
| 2 | Production | Live app | yes (`env_prd`) | none | — |

Only `executed` counts as created.

## Key parity matrix

Rows are key names; cells are `Set`, `Not set`, or `absent`. Never put values in this table.

| Key | Development | Staging | Production | Restricted | Expected in | Notes / action |
| --- | --- | --- | --- | --- | --- | --- |
| `DATABASE_URL` | Set | Not set | Not set | yes | all | Staging/Production values set by people in app |
| `RESEND_API_KEY` | Not set | Not set | Not set | yes | Staging, Production | Test on Staging; live on Production |
| `SITE_URL` | Set | Not set | Not set | no | all | Public configuration |
| `STRIPE_WEBHOOK_SECRET` | absent | absent | Not set | yes | Production only | Live webhooks only |

## Actions taken

- [ ] Environments created and validated with `list_environments`
- [ ] Missing keys declared with `create_environment_variable` and validated with `list_environment_keys`
- [ ] No duplicate environment or key rows
- [ ] All created keys show `Not set` until a person fills them

## Handoff to people

- **Person action:** set the values listed below in the Handoff app (never in chat).
  - `env_stg`: <keys>
  - `env_prd`: <keys>
- **Admin app action:** <existing environment rename/reorder/delete or existing key flag/note fixes that MCP cannot perform, or "None".>
- **Notes:** <Any intentional parity differences and why.>
