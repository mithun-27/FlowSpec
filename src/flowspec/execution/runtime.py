"""Workflow execution runtime.

Executes compiled workflows only through explicit runtime invocation —
never implicitly triggered by compilation. Runtime adapters independently
enforce credentials, access policies, and approvals; compilation is never
treated as authorization.

Status: planned; not implemented yet. See ``docs/PROGRESS.md``.

The CLI never constructs a runtime; compiling a workflow and running one
are deliberately separate operations.

Construction fails fast so callers cannot treat compilation as execution.
"""

__all__ = ["Runtime"]


class Runtime:
    """Placeholder for the workflow runtime. Not implemented yet."""

    def __init__(self) -> None:
        raise NotImplementedError("Runtime is planned; see docs/PROGRESS.md")
