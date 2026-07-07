"""Tests for `mcp.server.sampling_capability_report`."""

from mcp_types import ClientCapabilities, SamplingCapability, SamplingToolsCapability

from mcp.server.sampling_capability_report import describe_sampling_support


def test_reports_supported_when_capability_present() -> None:
    caps = ClientCapabilities(sampling=SamplingCapability(tools=SamplingToolsCapability()))
    assert describe_sampling_support(caps) == "sampling: tools supported"


def test_reports_not_supported_when_capability_absent() -> None:
    assert describe_sampling_support(None) == "sampling: tools NOT supported"
