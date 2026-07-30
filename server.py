import sys
import datetime
import math

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("test-mcp-server")


@mcp.tool()
def echo(message: str) -> str:
    """Echo back whatever message is sent. Useful as a basic connectivity test."""
    return f"Echo: {message}"


@mcp.tool()
def calculate(expression: str) -> str:
    """
    Safely evaluate a basic math expression, e.g. '2 + 2 * 3' or 'sqrt(16)'.
    Supports + - * / ** () and functions from the math module (sqrt, sin, log, etc).
    """
    allowed_names = {k: v for k, v in vars(math).items() if not k.startswith("__")}
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return f"{expression} = {result}"
    except Exception as e:
        return f"Error evaluating expression: {e}"


@mcp.tool()
def get_current_time(timezone_offset_hours: float = 0.0) -> str:
    """
    Get the current UTC time, optionally offset by a number of hours.
    Example: timezone_offset_hours=5.5 for IST.
    """
    now = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(
        hours=timezone_offset_hours
    )
    return now.strftime(f"%Y-%m-%d %H:%M:%S (UTC{timezone_offset_hours:+g})")


@mcp.tool()
def text_transform(text: str, operation: str) -> str:
    """
    Transform text. operation must be one of:
    'upper', 'lower', 'reverse', 'word_count', 'char_count'.
    """
    ops = {
        "upper": lambda t: t.upper(),
        "lower": lambda t: t.lower(),
        "reverse": lambda t: t[::-1],
        "word_count": lambda t: str(len(t.split())),
        "char_count": lambda t: str(len(t)),
    }
    if operation not in ops:
        return f"Unknown operation '{operation}'. Valid options: {list(ops.keys())}"
    return ops[operation](text)


@mcp.tool()
def list_server_tools() -> str:
    """List all tools currently registered on this test server (meta / self-check tool)."""
    tool_names = ["echo", "calculate", "get_current_time", "text_transform", "list_server_tools"]
    return "Available tools: " + ", ".join(tool_names)


if __name__ == "__main__":
    if "--http" in sys.argv:
        # Streamable HTTP: reachable over the network by ANY MCP client,
        # not just ones running on this machine. Good for real interoperability testing.
        mcp.settings.stateless_http = True
        mcp.run(transport="streamable-http")
    else:
        # stdio: local only, launched as a subprocess by the client.
        # This is what Claude Desktop / Claude Code use for local servers.
        mcp.run(transport="stdio")