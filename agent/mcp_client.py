import os
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8001/mcp")


def get_mcp_client():
    return MultiServerMCPClient(
        {
            "research_assistant": {
                "url": MCP_SERVER_URL,
                "transport": "streamable_http",
            }
        }
    )