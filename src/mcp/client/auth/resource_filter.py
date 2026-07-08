"""Filter requested resources against an allow-list.

A server or proxy that fronts several configured resources often needs to keep
only the requested resource URLs that fall under one of its configured
resources (same origin, path prefix). This applies the RFC 8707 matching rule
from :func:`check_resource_allowed` to each requested URL.
"""

from __future__ import annotations

from collections.abc import Iterable

from mcp.shared.auth_utils import check_resource_allowed


def allowed_resources(requested: Iterable[str], configured: str) -> list[str]:
    """Return the requested resource URLs allowed under ``configured``.

    Args:
        requested: Candidate resource URLs.
        configured: The configured resource the token is scoped to.

    Returns:
        The subset of ``requested`` that matches ``configured``, in input order.
    """
    return [r for r in requested if check_resource_allowed(r, configured)]
