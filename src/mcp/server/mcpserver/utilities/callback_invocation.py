"""Invoke user-supplied callbacks with optional context injection.

Some server extension points take a plain user callback (a lifecycle hook, a
notification observer) that may optionally declare a context parameter, just
like tools/resources/prompts do. This helper prepares the call arguments for
such a callback, injecting the request context into the declared parameter
when present.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from mcp.server.mcpserver.utilities.context_injection import find_context_parameter, inject_context


def prepare_callback_arguments(
    fn: Callable[..., Any],
    arguments: dict[str, Any],
    context: Any | None,
) -> dict[str, Any]:
    """Build the kwargs for calling ``fn``, injecting ``context`` if it asks for one.

    Args:
        fn: The user callback about to be invoked.
        arguments: The base keyword arguments for the call.
        context: The request context to inject, if the callback declares a
            context parameter.

    Returns:
        The keyword arguments to call ``fn`` with.
    """
    context_kwarg = find_context_parameter(fn)
    return inject_context(fn, arguments, context, context_kwarg)
