"""Classify resource URIs as dynamic (templated) or static (concrete).

A resource browser or registry often needs to split a set of resource URIs
into the ones that carry template parameters (and must be matched/expanded)
and the ones that are concrete addresses. This uses the shared
:meth:`UriTemplate.is_template` heuristic so the split matches how the router
itself decides whether a URI needs template handling.
"""

from __future__ import annotations

from collections.abc import Iterable

from mcp.shared.uri_template import UriTemplate


def partition_resource_uris(uris: Iterable[str]) -> tuple[list[str], list[str]]:
    """Split ``uris`` into ``(dynamic, static)``.

    A URI is *dynamic* if it contains a template expression (per
    :meth:`UriTemplate.is_template`), otherwise *static*.

    Returns:
        A ``(dynamic, static)`` pair of lists, each preserving input order.
    """
    dynamic: list[str] = []
    static: list[str] = []
    for uri in uris:
        (dynamic if UriTemplate.is_template(uri) else static).append(uri)
    return dynamic, static
