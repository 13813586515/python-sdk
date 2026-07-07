"""Helpers for composing human-readable summaries of MCP capabilities.

Client-side utilities that turn lists of tools/resources into display strings
for a UI (a tool picker, a capabilities overview, a help listing). These build
on :func:`mcp.shared.metadata_utils.get_display_name` so server-provided titles
are honoured consistently.
"""

from collections.abc import Iterable

from mcp_types import Tool

from mcp.shared.metadata_utils import get_display_name


def format_tools_overview(tools: Iterable[Tool]) -> str:
    """Render a human-readable overview of tools for display to an end user.

    Produces a newline-separated bullet list; each line is the tool's display
    name (resolved via :func:`get_display_name`, so a server-provided title is
    honoured) optionally followed by its description.

    Args:
        tools: The tools to summarise, in the order they should appear.

    Returns:
        A newline-separated string, one bullet per tool. Empty input yields "".
    """
    lines: list[str] = []
    for tool in tools:
        label = get_display_name(tool)
        description = tool.description or ""
        lines.append(f"- {label}: {description}" if description else f"- {label}")
    return "\n".join(lines)
