"""Tests for `mcp.client.auth.resource_filter`."""

from mcp.client.auth.resource_filter import allowed_resources


def test_keeps_only_resources_under_the_configured_one() -> None:
    result = allowed_resources(
        ["https://api.example.com/v1", "https://api.example.com/v1/tools", "https://other.example.com/v1"],
        "https://api.example.com/v1",
    )
    assert result == ["https://api.example.com/v1", "https://api.example.com/v1/tools"]


def test_empty_requested_yields_empty() -> None:
    assert allowed_resources([], "https://api.example.com/") == []
