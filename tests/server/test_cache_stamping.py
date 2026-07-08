"""Tests for `mcp.server.cache_stamping`."""

from mcp_types import ListToolsResult

from mcp.server.caching import CacheHint
from mcp.server.cache_stamping import stamp_results


def test_stamp_results_fills_unset_fields_on_each() -> None:
    results = [ListToolsResult(tools=[]), ListToolsResult(tools=[])]
    stamped = stamp_results(results, CacheHint(ttl_ms=60_000, scope="public"))
    assert [(r.ttl_ms, r.cache_scope) for r in stamped] == [(60_000, "public"), (60_000, "public")]


def test_stamp_results_of_empty_is_empty() -> None:
    assert stamp_results([], CacheHint()) == []
