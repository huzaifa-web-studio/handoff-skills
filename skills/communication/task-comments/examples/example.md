# Example: handover comment with a blocker

**User:** "Add a comment that the CSV import is ready for review except for the broken date parsing."

1. `get_milestone` and `list_comments` for `prj_shop/mil_import`. Existing root comments do not cover handover. No open change request is needed because this is reporting within scope.
2. `create_comment`:

```json
{
  "projectId":"prj_shop","milestoneId":"mil_import",
  "markdown":"**Ready for review (with one gap)**\n\n- Implemented CSV upload and validation.\n- Verified: unit tests for comma and quoted fields pass; manual import of 50 rows works.\n- Gap: dates in `DD/MM/YYYY` format fail validation; tracked separately.\n- Evidence: see the linked test report.\n\nPlease review the upload flow before we mark acceptance.",
  "clientNonce":"import-handover-20261215-01"
}
```
3. If executed, read `list_comments` and confirm it appears. If approval is needed, report that.

To reply to an existing review question with root id `cmt_root`, call `create_comment` with `"parentId":"cmt_root"`. If later correcting your own comment, merge the correction into the full markdown and call `update_comment` with the comment id; never claim it was deleted.
