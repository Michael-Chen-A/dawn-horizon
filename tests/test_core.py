"""Tests for dawn-horizon."""
from dawn.core import run


def test_run():
    result = run()
    assert result.ok
