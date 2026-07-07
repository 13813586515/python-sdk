"""Client capability introspection for sampling.

Before a server issues a sampling request with tools, it can be useful to
report up front — in logs or a readiness check — whether the connected client
actually advertises the `sampling.tools` capability, rather than discovering it
only when a request is rejected.
"""

from __future__ import annotations

from mcp_types import ClientCapabilities

from mcp.server.validation import check_sampling_tools_capability


def describe_sampling_support(client_caps: ClientCapabilities | None) -> str:
    """Return a human-readable line describing the client's sampling-tools support."""
    if check_sampling_tools_capability(client_caps):
        return "sampling: tools supported"
    return "sampling: tools NOT supported"
