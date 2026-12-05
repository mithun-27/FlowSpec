"""Shared pytest fixtures for the FlowSpec test suite.

Provides stable paths to the repository examples so tests can compile real
workflow fixtures without hard-coding locations.
"""

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def examples_dir() -> Path:
    """Path to the repository's examples directory."""
    return REPO_ROOT / "examples"


@pytest.fixture
def invoice_example_dir(examples_dir: Path) -> Path:
    """Path to the invoice_processing example project."""
    return examples_dir / "invoice_processing"
