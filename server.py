from fastmcp import FastMCP

mcp = FastMCP("demo-server")

@mcp.tool()
def greet(name: str) -> str:
    """Greets a person by name."""
    return f"Hello {name}, from MCP over HTTP!"

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
