"""Tests for `mcp.server.mcpserver.resources.path_filtering`."""

from mcp.server.mcpserver.resources.path_filtering import within_origin_paths


def test_drops_paths_that_escape_their_origin() -> None:
    result = within_origin_paths(["docs/readme.txt", "../etc/passwd", "data/report.csv"])
    assert result == ["docs/readme.txt", "data/report.csv"]


def test_empty_input_yields_empty() -> None:
    assert within_origin_paths([]) == []
