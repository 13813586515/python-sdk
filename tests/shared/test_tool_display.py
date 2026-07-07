"""Tests for `mcp.shared.tool_display` summary helpers."""

from mcp_types import Tool

from mcp.shared.tool_display import format_tools_overview


def test_format_tools_overview_lists_display_name_and_description() -> None:
    tools = [
        Tool(name="search_books", title="Search the catalog", description="Find books by title", input_schema={}),
        Tool(name="ping", description="Health check", input_schema={}),
    ]
    overview = format_tools_overview(tools)
    assert overview == "- Search the catalog: Find books by title\n- ping: Health check"


def test_format_tools_overview_of_empty_input_is_empty_string() -> None:
    assert format_tools_overview([]) == ""
