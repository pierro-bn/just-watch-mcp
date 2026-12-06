import asyncio
import sys
from pathlib import Path

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


@pytest.mark.parametrize("entry_point", ["python", "just-watch-mcp", "mcp-justwatch"])
def test_stdio_entry_points(entry_point):
    async def discover_tools():
        python = Path(sys.executable)
        if entry_point == "python":
            command, args = python, ["-m", "mcp_justwatch"]
        else:
            suffix = ".exe" if sys.platform == "win32" else ""
            command, args = python.with_name(entry_point + suffix), []
        server = StdioServerParameters(
            command=str(command),
            args=args,
            env={"FASTMCP_CHECK_FOR_UPDATES": "off"},
        )
        async with (
            asyncio.timeout(30),
            stdio_client(server) as (read, write),
            ClientSession(read, write) as session,
        ):
            initialized = await session.initialize()
            assert initialized.server_info.name == "just-watch-mcp"
            tools = await session.list_tools()
            assert {tool.name for tool in tools.tools} == {
                "search_content",
                "get_details",
                "get_offers_for_countries",
            }

    asyncio.run(discover_tools())
