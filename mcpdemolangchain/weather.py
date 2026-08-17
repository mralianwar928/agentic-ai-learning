from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """get weather location"""
    return"its always raining in wurzburg"

if __name__=="__main__":
    mcp.run(transport="streamable-http")