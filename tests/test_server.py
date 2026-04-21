"""Basic tests for the OCP Viewer MCP Server."""

import pytest


def test_import():
    """Test that the module can be imported."""
    from ocp_viewer_mcp import server
    assert hasattr(server, 'server')
    assert hasattr(server, 'main')


def test_server_name():
    """Test that the server has the correct name."""
    from ocp_viewer_mcp.server import server
    assert server.name == "ocp-viewer"


@pytest.mark.asyncio
async def test_list_tools():
    """Test that tools are listed correctly."""
    from ocp_viewer_mcp.server import list_tools
    
    tools = await list_tools()
    assert len(tools) == 1
    assert tools[0].name == "capture_ocp_screenshot"
    assert "port" in tools[0].inputSchema["properties"]
    assert "wait_ms" in tools[0].inputSchema["properties"]


@pytest.mark.asyncio
async def test_capture_screenshot_returns_original_image_detail(monkeypatch):
    """Test that image responses include original image detail metadata."""
    from ocp_viewer_mcp.server import call_tool

    monkeypatch.setattr(
        "ocp_viewer_mcp.server.capture_screenshot_sync",
        lambda port, filepath: b"fake-image-bytes",
    )

    result = await call_tool("capture_ocp_screenshot", {"wait_ms": 0})

    assert len(result) == 1
    assert result[0].type == "image"
    assert result[0].meta == {"codex/imageDetail": "original"}
