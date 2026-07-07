"""Tests for `mcp.server.mcpserver.tools.name_diagnostics`."""

import logging

import pytest

from mcp.server.mcpserver.tools.name_diagnostics import warn_about_nonconforming_names


def test_conforming_names_produce_no_warnings_and_empty_result(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        invalid = warn_about_nonconforming_names(["get_user", "search-books", "list.items"])
    assert invalid == []
    assert caplog.text == ""


def test_invalid_names_are_returned(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        invalid = warn_about_nonconforming_names(["ok_name", ""])
    assert invalid == [""]
