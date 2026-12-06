"""Dependency graph construction and analysis.

Submodules:

- ``graph`` — the ``WorkflowGraph`` data structure.
- ``dependency`` — dependency extraction and edge definitions.
- ``cycle_detection`` — circular dependency detection (E301).
- ``topological_sort`` — Kahn's algorithm execution ordering.
- ``reachability`` — reachability and dead-step analysis (E303),
  implemented for v0.1.0 on otherwise-clean workflows.
- ``scheduler`` — parallel execution stage generation.

Status: implemented for the v0.1.0 compiler foundation; see
``docs/PROGRESS.md``.

Ordering is deterministic: whenever several steps are ready at once, the
ready set is processed in sorted step-id order. The same graph therefore
always produces the same topological order and the same parallel stages.

Graphs are built from resolved references only; unresolved names produce no
edges.
"""
