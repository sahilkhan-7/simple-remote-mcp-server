from fastmcp import FastMCP
import random

mcp = FastMCP("TestRemoteServer")

@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.tool
def generate_random_number(lower_bound: int, upper_bound: int) -> int:
    """Generate a random number between 1 and 100."""

    return random.randint(lower_bound, upper_bound)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)