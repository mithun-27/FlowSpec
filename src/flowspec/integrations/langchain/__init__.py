"""LangChain workflow adapter.

Converts LangChain workflow definitions into FlowSpec's canonical AST or
IR so they can be compiled and validated by the same core pipeline.

The adapter translates structure only; it does not run the LangChain
workflow.

Status: planned for v0.5.0; not implemented yet. See ``docs/PROGRESS.md``.
"""
