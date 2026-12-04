"""Python function tool registration.

Lets developers register Python functions as FlowSpec tools, using
annotations where available and explicit registration for functions
without sufficient annotations. Registered functions are never executed
during compilation. Registration inspects signatures and annotations only;
it never calls the function.

Status: planned for v0.3.0; not implemented yet. See ``docs/PROGRESS.md``.
"""
