"""Batch pre-flight diagnostics for tool names.

When a server registers a batch of tools at once (e.g. loaded from a plugin
manifest or generated from an OpenAPI spec), it is helpful to surface every
non-conforming name up front rather than one warning per registration call.
This module walks a collection of proposed names and emits the standard
SEP-986 warnings for each, reusing the shared validation primitives.
"""

from __future__ import annotations

from collections.abc import Iterable

from mcp.shared.tool_name_validation import issue_tool_name_warning, validate_tool_name


def warn_about_nonconforming_names(names: Iterable[str]) -> list[str]:
    """Emit SEP-986 warnings for every non-conforming name in ``names``.

    Args:
        names: Proposed tool names to check, in registration order.

    Returns:
        The list of names that are invalid (``is_valid is False``); conforming
        names produce no warning and are absent from the result.
    """
    invalid: list[str] = []
    for name in names:
        result = validate_tool_name(name)
        issue_tool_name_warning(name, result.warnings)
        if not result.is_valid:
            invalid.append(name)
    return invalid
