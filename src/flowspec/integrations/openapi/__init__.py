"""OpenAPI 3.x integration.

Converts OpenAPI operations — path parameters, query parameters, headers,
request bodies, response schemas, enumerations, and resolvable references —
into FlowSpec tool definitions with authentication metadata preserved.

API execution stays strictly separate from schema import and compilation.
Import reads the specification only; it makes no HTTP requests to the
described API.

Status: planned for v0.3.0; not implemented yet. See ``docs/PROGRESS.md``.
"""
