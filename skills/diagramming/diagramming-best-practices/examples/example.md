# Example: reviewing a cluttered architecture diagram

**User:** "Our architecture diagram is unreadable. Fix it."

1. `get_diagram` with high limits and page until complete. It has 42 nodes, 61 edges, 11 colours used inconsistently, and unlabeled arrows between services.
2. Propose an overview of 10 core nodes and a second detail diagram for payments instead of squeezing everything into one.
3. Before editing, present the split. On confirmation, use `diagram-editing` to update labels and tones, move secondary detail with `set_diagram_graph` only after a full read (or create a new detail diagram), and apply `layout_diagram` direction TB.
4. Read back and report: node/edge counts, remaining risks and that no export is available.

If the diagram is shared, check for internal hostnames and ask before removing detail that clients may need.
