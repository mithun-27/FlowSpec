"""The FlowSpec package version.

Lives in its own module so submodules (for example the IR) can import it
without importing the package root and its public API first.

This is a development version string, not an IR schema version; the IR uses
its own ``IR_VERSION``, which changes only on breaking IR changes.
"""

__version__ = "0.1.0.dev0"
