from mcp_server.tools import search, notes, report, filter


def register_tools(mcp) -> None:
    search.register(mcp)
    notes.register(mcp)
    report.register(mcp)
    filter.register(mcp)