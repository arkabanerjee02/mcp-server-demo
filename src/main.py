from fastmcp import FastMCP
import os
import aiosqlite  # Changed: sqlite3 → aiosqlite
import tempfile
import random


mcp = FastMCP("ExpenseTracker")

@mcp.tool()
def generate_random_number(low: int = 1, high: int = 100) -> int:
    """Return a random integer between low and high (both included)."""
    return random.randint(low, high)

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    # mcp.run()