"""Screening for server-configured resource roots.

When a server is configured with a set of filesystem roots to serve (from a
config file, environment, or plugin manifest), those roots must be relative,
sandbox-safe values — an absolute or drive-relative root would let a request
escape the intended tree once joined. This module screens a batch of proposed
roots up front and reports the ones that are unsafe.
"""

from __future__ import annotations

from collections.abc import Iterable

from mcp.shared.path_security import contains_path_traversal, is_absolute_path


def is_safe_root(value: str) -> bool:
    """Whether ``value`` is safe to use as a relative resource root.

    A root is unsafe if it is an absolute/drive path (it would discard the
    intended base when joined) or contains ``..`` traversal.
    """
    return not (is_absolute_path(value) or contains_path_traversal(value))


def reject_unsafe_roots(roots: Iterable[str]) -> list[str]:
    """Return the subset of ``roots`` that are unsafe to serve.

    Args:
        roots: Proposed resource root paths.

    Returns:
        The roots that failed screening, in input order (empty if all safe).
    """
    return [root for root in roots if not is_safe_root(root)]
