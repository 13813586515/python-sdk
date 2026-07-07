"""Filter user-supplied relative paths to those that stay within their origin.

A handler that accepts a batch of relative paths (e.g. a multi-file read, or a
manifest of includes) can drop the ones that would escape their origin before
touching the filesystem, using the base-free :func:`contains_path_traversal`
check. Paths that stay within their starting directory — including ones whose
``..`` is balanced by prior descent — are kept.
"""

from __future__ import annotations

from collections.abc import Iterable

from mcp.shared.path_security import contains_path_traversal


def within_origin_paths(paths: Iterable[str]) -> list[str]:
    """Return the paths that do not escape their origin.

    Args:
        paths: Candidate relative paths.

    Returns:
        The subset that stays within its starting directory, in input order.
    """
    return [p for p in paths if not contains_path_traversal(p)]
