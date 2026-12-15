# Example: user journey without a journey preset

**Request:** "Show the password reset journey for customers and support."

1. `get_diagram_catalog` lists no `journey` kind. Choose `flowchart`.
2. Use `list_diagram_shapes` to verify `pill`, `round`, `diamond`, `note`; use `get_diagram_template` `{"kind":"flowchart"}` as reference.
3. Model stages as nodes (`start`, `request`, `email`, `verify`, `reset`, `done`, `expired`) and note touchpoints such as "Email link" and "Support ticket". Branches labelled "link valid" / "expired".
4. Create with `create_diagram` under `kind:"flowchart"`. Tell the user: "There is no dedicated journey preset; this uses the flowchart preset so it stays editable."
5. Read back with `get_diagram`. Pain points and emotions can be captured in `note` nodes; do not imply a quantitative journey analytics object exists.

## Label readability

Type conventions do not excuse technical prose. `Verify link is valid and not expired` becomes `Link valid?`; `Order Creation API Service` becomes `Order API`. Model semantics with shapes and fields, not paragraph labels.
