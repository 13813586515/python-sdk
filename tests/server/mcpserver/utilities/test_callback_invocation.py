"""Tests for `mcp.server.mcpserver.utilities.callback_invocation`."""

from mcp.server.mcpserver.context import Context
from mcp.server.mcpserver.utilities.callback_invocation import prepare_callback_arguments


def test_context_is_injected_when_the_callback_declares_it() -> None:
    def hook(value: int, ctx: Context) -> None: ...

    args = prepare_callback_arguments(hook, {"value": 1}, context="CTX")
    assert args == {"value": 1, "ctx": "CTX"}


def test_no_context_parameter_leaves_arguments_untouched() -> None:
    def hook(value: int) -> None: ...

    args = prepare_callback_arguments(hook, {"value": 1}, context="CTX")
    assert args == {"value": 1}
