"""Diagnostics for the input-required flow across a set of handlers.

A server author wiring up many tools can use this to audit, up front, which of
their handler functions declare an `InputRequiredResult` return arm (the
multi-round input-required flow) — for logging, docs generation, or a
registration-time sanity report — reusing the same detection the registrar uses.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

from mcp.server.mcpserver.resolve import returns_input_required


def handlers_using_input_required(fns: Iterable[Callable[..., Any]]) -> list[Callable[..., Any]]:
    """Return the handlers whose return annotation declares an InputRequiredResult arm.

    Args:
        fns: Candidate handler functions.

    Returns:
        The subset that uses the input-required flow, in input order.
    """
    return [fn for fn in fns if returns_input_required(fn)]
