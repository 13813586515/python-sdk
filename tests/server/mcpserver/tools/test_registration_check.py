"""Tests for `mcp.server.mcpserver.tools.registration_check`."""

from mcp.server.mcpserver.tools.registration_check import find_invalid_tool_signatures


def test_ordinary_handlers_all_register_successfully() -> None:
    async def greet(name: str) -> str:
        return f"hello {name}"

    def add(a: int, b: int) -> int:
        return a + b

    assert find_invalid_tool_signatures([greet, add]) == []


def test_empty_input_yields_empty() -> None:
    assert find_invalid_tool_signatures([]) == []
