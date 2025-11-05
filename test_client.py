#!/usr/bin/env python3
"""
Simple CLI client to test the Weather MCP server directly from the terminal.
Usage: python3 test_client.py "city name"
"""

import sys
import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_weather(city: str):
    """
    Test the weather MCP server by asking for weather in a specific city.

    Args:
        city: Name of the city to get weather for
    """
    # Server parameters - path to your MCP server
    server_params = StdioServerParameters(
        command="python3",
        args=["src/server.py"],
        env=None  # Will use .env file
    )

    print(f"🔌 Connecting to Weather MCP Server...")

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the session
            await session.initialize()
            print(f"✅ Connected to server\n")

            # List available tools
            tools = await session.list_tools()
            print(f"📋 Available tools:")
            for tool in tools.tools:
                print(f"   - {tool.name}: {tool.description}\n")

            # Call the weather tool
            print(f"🌤️  Fetching weather for: {city}")
            print("-" * 50)

            result = await session.call_tool(
                "get_weather",
                arguments={"city": city}
            )

            # Display the result
            for content in result.content:
                if hasattr(content, 'text'):
                    print(content.text)

            print("-" * 50)


def main():
    """Main entry point for the CLI client."""
    if len(sys.argv) < 2:
        print("Usage: python3 test_client.py \"city name\"")
        print("\nExamples:")
        print("  python3 test_client.py Tbilisi")
        print("  python3 test_client.py London")
        print("  python3 test_client.py \"New York\"")
        sys.exit(1)

    city = " ".join(sys.argv[1:])

    try:
        asyncio.run(test_weather(city))
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
