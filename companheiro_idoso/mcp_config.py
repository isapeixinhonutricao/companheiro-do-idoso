from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, SseServerParams

calendar_mcp = MCPToolset(
    connection_params=SseServerParams(
        url="https://calendar.google.com/calendar/mcp",
    )
)
