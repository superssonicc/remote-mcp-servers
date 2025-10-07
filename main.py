from fastmcp import FastMCP
import random 
import json

mcp = FastMCP("Simple Remote Server")

@mcp.tool
def add(a: int, b: int) -> int:
    """
    Adds two integers and returns their sum.

    Args:
        a (int): First integer to add
        b (int): Second integer to add

    Returns:
        int: The sum of a and b
    """
    return a + b

@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """
    Generates a random integer between min_val and max_val (inclusive).

    Args:
        min_val (int, optional): The minimum value of the range. Defaults to 1.
        max_val (int, optional): The maximum value of the range. Defaults to 100.

    Returns:
        int: A random integer between min_val and max_val
    """
    return random.randint(min_val, max_val)

@mcp.resource("info://server")
def server_info()-> str:
    """Get information about this server"""
    info = {
        "name": "Simple Remote Server",
        "description": "A simple remote server with some tools",
        "version": "0.0.1",
        "author": "Kuldeep Kumar",
        "author_email": "kuldeepkumar@ups.com",
        "tools": [
            {
                "name": "add",
                "description": "Adds two integers and returns their sum",
                "parameters": [
                    {
                        "name": "a",
                        "description": "First integer to add",
                        "type": "int"
                    },
                    {
                        "name": "b",
                        "description": "Second integer to add",
                        "type": "int"
                    }
                ],
                "return": {
                    "description": "The sum of a and b",
                    "type": "int"
                }
            },
            {
                "name": "random_number",
                "description": "Generates a random integer between min_val and max_val (inclusive)",
                "parameters": [
                    {
                        "name": "min_val",
                        "description": "The minimum value of the range",
                        "type": "int",
                        "default": 1
                    },
                    {
                        "name": "max_val",
                        "description": "The maximum value of the range",
                        "type": "int",
                        "default": 100
                    }
                ],
                "return": {
                    "description": "A random integer between min_val and max_val",
                    "type": "int"
                }
            }
        ]
    }
    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)