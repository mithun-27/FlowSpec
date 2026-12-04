"""LangGraph workflow adapter.

Converts LangGraph workflow definitions into FlowSpec's canonical AST or
IR so they can be compiled and validated by the same core pipeline.

The adapter translates structure only; it does not run the LangGraph
workflow.

Status: planned for v0.5.0; not implemented yet. See ``docs/PROGRESS.md``.
"""
