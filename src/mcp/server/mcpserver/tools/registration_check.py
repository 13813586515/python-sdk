"""Pre-flight registration checks for a batch of candidate tool handlers.

A server author wiring up many handler functions at once (e.g. auto-discovered
from a plugin package) can use this to find out, before actually registering
them, which ones would fail registration - without building the server or
catching the exception at each call site by hand.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

from mcp.server.mcpserver.exceptions import InvalidSignature
from mcp.server.mcpserver.tools.base import Tool


def find_invalid_tool_signatures(fns: Iterable[Callable[..., Any]]) -> list[Callable[..., Any]]:
    """Return the subset of `fns` that would fail `Tool.from_function`.

    Args:
        fns: Candidate handler functions.

    Returns:
        The functions whose signature `Tool.from_function` rejects, in input order.
    """
    invalid: list[Callable[..., Any]] = []
    for fn in fns:
        try:
            Tool.from_function(fn)
        except InvalidSignature:
            invalid.append(fn)
    return invalid
