"""Tests for `mcp.server.mcpserver.resources.uri_classification`."""

from mcp.server.mcpserver.resources.uri_classification import partition_resource_uris


def test_partitions_templated_and_concrete_uris() -> None:
    dynamic, static = partition_resource_uris(
        ["file://docs/{name}", "file://docs/readme.txt", "weather://{city}/current"]
    )
    assert dynamic == ["file://docs/{name}", "weather://{city}/current"]
    assert static == ["file://docs/readme.txt"]


def test_empty_input_yields_two_empty_lists() -> None:
    assert partition_resource_uris([]) == ([], [])
