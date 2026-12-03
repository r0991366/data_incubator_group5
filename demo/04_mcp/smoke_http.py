"""Verify native Streamable HTTP MCP transport independently of WebUI."""
import asyncio
import json
from pathlib import Path
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def main():
    async with streamablehttp_client("http://127.0.0.1:8765/mcp") as (read, write, _):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            tools = await session.list_tools()
            assert [t.name for t in tools.tools] == ["fetch_nist_autocorrelation"]
            result = await session.call_tool("fetch_nist_autocorrelation", {})
            assert not result.isError
            data = {"url": "http://127.0.0.1:8765/mcp", "initialize": init.model_dump(mode="json"),
                    "tools_list": tools.model_dump(mode="json"), "tool_result": result.model_dump(mode="json")}
            out = Path(__file__).parent / "evidence" / "streamable_http_smoke.json"
            out.write_text(json.dumps(data, indent=2), encoding="utf-8")
            print("PASS: initialize, list_tools, live HTTPS call_tool over Streamable HTTP")


if __name__ == "__main__":
    asyncio.run(main())
