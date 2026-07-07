"""Tests for `mcp.server.mcpserver.resources.root_screening`."""

from mcp.server.mcpserver.resources.root_screening import is_safe_root, reject_unsafe_roots


def test_relative_roots_are_safe() -> None:
    assert is_safe_root("docs")
    assert is_safe_root("data/public")


def test_absolute_and_traversal_roots_are_rejected() -> None:
    unsafe = reject_unsafe_roots(["docs", "/etc/passwd", "data", "../secrets"])
    assert unsafe == ["/etc/passwd", "../secrets"]
