"""Tests for `mcp.server.mcpserver.input_required_audit`."""

from mcp_types import InputRequiredResult

from mcp.server.mcpserver.input_required_audit import handlers_using_input_required


def test_detects_handlers_with_an_input_required_return() -> None:
    async def wants_input() -> InputRequiredResult:
        raise NotImplementedError

    async def plain() -> str:
        return "ok"

    assert handlers_using_input_required([wants_input, plain]) == [wants_input]


def test_empty_input_yields_empty() -> None:
    assert handlers_using_input_required([]) == []
