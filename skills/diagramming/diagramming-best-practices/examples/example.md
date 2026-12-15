# Example: reviewing a cluttered architecture diagram

**User:** "Our architecture diagram is unreadable. Fix it."

1. `get_diagram` with high limits and page until complete. It has 42 nodes, 61 edges, 11 colours used inconsistently, and unlabeled arrows between services.
2. Propose an overview of 10 core nodes and a second detail diagram for payments instead of squeezing everything into one.
3. Before editing, present the split. On confirmation, use `diagram-editing` to update labels and tones, move secondary detail with `set_diagram_graph` only after a full read (or create a new detail diagram), and apply `layout_diagram` direction TB.
4. Read back and report: node/edge counts, remaining risks and that no export is available.

If the diagram is shared, check for internal hostnames and ask before removing detail that clients may need.

## Repairing the reported failure mode

A valid graph is not necessarily readable. Repair in this order:

| Bad | Good |
|---|---|
| `POST /api/v1/invoices -> validate payload, calculate tax and persist invoice` | `Create invoice` |
| `Service that listens to order events and sends customer notifications` | `Notification worker` |
| `If session cookie exists and has not expired, allow request` | `Session valid?` |
| ordinary node at 600×300 px | no explicit size; use the default (~190×76) |
| `frame` shape used for a normal step | `service`/`round` shape; reserve frames for grouping |

Do not respond by shrinking font or creating a giant canvas. Shorten labels, remove detail from nodes, split the diagram, then relayout. After writing, ask a person to inspect the rendered result; data read-back cannot prove visual readability.
