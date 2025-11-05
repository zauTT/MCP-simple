"""
MCP Weather Server - A simple Model Context Protocol server for weather information.

This server provides a 'get_weather' tool that can be used by AI assistants
to fetch real-time weather data for any city.
"""

import asyncio
import logging
from typing import Any
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp import types

from weather_api import WeatherAPI, WeatherAPIError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("weather-mcp-server")

# Initialize the MCP server
server = Server("weather-mcp-server")

# Initialize weather API client
weather_api = WeatherAPI()


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """
    List available tools.

    Returns a list of tools that this MCP server provides.
    """
    return [
        types.Tool(
            name="get_weather",
            description="Get current weather information for a specified city. "
                       "Returns temperature, conditions, humidity, wind speed, and more.",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city to get weather for (e.g., 'Tbilisi', 'London', 'New York')"
                    }
                },
                "required": ["city"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(
    name: str,
    arguments: dict[str, Any]
) -> list[types.TextContent]:
    """
    Handle tool execution requests.

    Args:
        name: The name of the tool to execute
        arguments: Dictionary of arguments for the tool

    Returns:
        List of TextContent responses
    """
    if name != "get_weather":
        raise ValueError(f"Unknown tool: {name}")

    if "city" not in arguments:
        raise ValueError("Missing required argument: city")

    city = arguments["city"]

    try:
        logger.info(f"Fetching weather for city: {city}")

        # Get weather data from the API
        weather_data = weather_api.get_weather(city)

        # Format the response
        response_text = weather_api.format_weather_response(weather_data)

        logger.info(f"Successfully fetched weather for {city}")

        return [
            types.TextContent(
                type="text",
                text=response_text
            )
        ]

    except WeatherAPIError as e:
        error_message = f"Weather API Error: {str(e)}"
        logger.error(error_message)
        return [
            types.TextContent(
                type="text",
                text=error_message
            )
        ]
    except Exception as e:
        error_message = f"Unexpected error: {str(e)}"
        logger.error(error_message)
        return [
            types.TextContent(
                type="text",
                text=error_message
            )
        ]


async def main():
    """
    Main entry point for the MCP weather server.

    Starts the server using stdio transport for communication.
    """
    logger.info("Starting Weather MCP Server...")

    async with stdio_server() as (read_stream, write_stream):
        init_options = InitializationOptions(
            server_name="weather-mcp-server",
            server_version="1.0.0",
            capabilities=server.get_capabilities(
                notification_options=NotificationOptions(),
                experimental_capabilities={}
            )
        )

        await server.run(
            read_stream,
            write_stream,
            init_options
        )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise
