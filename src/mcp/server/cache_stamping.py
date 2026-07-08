"""Apply a single cache hint to a batch of results.

A server that produces several cacheable results in one place (e.g. fanning a
list out into per-item results, or pre-stamping a warmed cache) can stamp them
all with one freshness hint here, rather than calling the per-result helper at
each site.
"""

from __future__ import annotations

from collections.abc import Iterable

import mcp_types as types

from mcp.server.caching import CacheHint, apply_cache_hint


def stamp_results(results: Iterable[types.CacheableResult], hint: CacheHint) -> list[types.CacheableResult]:
    """Return each result with ``hint`` applied (unset fields filled).

    Args:
        results: The cacheable results to stamp.
        hint: The freshness hint to apply to each.

    Returns:
        A list of stamped results, in input order.
    """
    return [apply_cache_hint(result, hint) for result in results]
