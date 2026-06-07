from fastmcp import FastMCP
from mcp_server.tools import register_tools

mcp = FastMCP(
    name="Research Assistant MCP Server",
    instructions=(
        "A personal AI research assistant that can search the web, "
        "save notes, read saved notes, and generate research reports. "
        "Use the provided tools to conduct thorough research on any topic."
    ),
)

register_tools(mcp)

if __name__ == "__main__":
    print("🚀 Starting Research Assistant MCP Server...")
    print("📡 Transport : Streamable HTTP")
    print("🌐 Address   : http://localhost:8001/mcp")
    print("─" * 50)
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8001)