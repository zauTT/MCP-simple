# Weather MCP Server

A simple Model Context Protocol (MCP) server that provides real-time weather information. This server can be used by AI assistants like Claude to fetch and display current weather data for any city in the world.

## What is MCP?

The Model Context Protocol (MCP) is a standard that allows AI assistants to connect to external data sources and tools. This weather server implements MCP to provide weather information that AI assistants can access and use in conversations.

## Features

- Fetch real-time weather data for any city
- Returns temperature, humidity, wind speed, and weather conditions
- Conversational response format
- Error handling for invalid cities and API issues
- Follows MCP protocol standards

## Project Structure

```
weather-mcp-server/
├── src/
│   ├── __init__.py         # Package initialization
│   ├── server.py           # Main MCP server implementation
│   └── weather_api.py      # Weather API integration
├── test_client.py          # CLI client for terminal testing
├── README.md               # This file
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment variables
└── .gitignore             # Git ignore rules
```

## Prerequisites

- Python 3.10 or higher
- An OpenWeatherMap API key (free tier works fine)

## Setup Instructions

### 1. Clone or navigate to the project

```bash
cd MCP-simple
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Get your OpenWeatherMap API key

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to API keys section
4. Copy your API key

### 6. Configure environment variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit the `.env` file and add your API key:

```
OPENWEATHER_API_KEY=your_actual_api_key_here
```

## Usage

### Quick Test - CLI Client (Recommended)

The easiest way to test your server directly in the terminal:

```bash
python3 test_client.py Tbilisi
python3 test_client.py London
python3 test_client.py "New York"
```

This will:
- Start the MCP server
- Connect to it
- Fetch weather data for the specified city
- Display results right in your terminal

### Running the MCP Server

Start the server by running:

```bash
python src/server.py
```

The server will start and wait for MCP protocol messages via stdin/stdout.

### Testing with MCP Inspector

To test your server interactively, you can use the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector python src/server.py
```

This will open a web interface where you can:
1. See the available tools (get_weather)
2. Test the tool by providing a city name
3. View the responses

### Using with Claude Desktop

To use this server with Claude Desktop, add it to your Claude configuration:

**On macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

**On Windows:** `%APPDATA%/Claude/claude_desktop_config.json`

Add this configuration:

```json
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["/absolute/path/to/MCP-simple/src/server.py"],
      "env": {
        "OPENWEATHER_API_KEY": "your_api_key_here"
      }
    }
  }
}
```

Replace `/absolute/path/to/MCP-simple` with the actual path to your project.

After restarting Claude Desktop, you can ask questions like:
- "What's the weather today in Tbilisi?"
- "Tell me about the weather in London"
- "How's the weather in Tokyo right now?"

## How It Works

### 1. Weather API Integration ([weather_api.py](src/weather_api.py))

The `WeatherAPI` class handles communication with OpenWeatherMap:
- Fetches current weather data using the city name
- Handles errors (invalid cities, API issues, network problems)
- Formats raw API data into a readable format

### 2. MCP Server ([server.py](src/server.py))

The MCP server provides:
- **Tool Registration**: Registers the `get_weather` tool with a description and schema
- **Tool Execution**: Handles requests to get weather data
- **Response Formatting**: Returns weather information in a conversational format
- **Error Handling**: Provides helpful error messages when something goes wrong

### 3. MCP Protocol Flow

```
AI Assistant (Claude)
    ↓
    | "What's the weather in Tbilisi?"
    ↓
MCP Server (server.py)
    ↓
    | Calls get_weather tool
    ↓
Weather API (weather_api.py)
    ↓
    | Fetches from OpenWeatherMap
    ↓
Returns formatted weather data
    ↓
AI Assistant displays response to user
```

## Example Queries

Once integrated with Claude, you can ask:

- "What's the weather like in Paris?"
- "How cold is it in Moscow right now?"
- "Is it raining in Seattle?"
- "What's the temperature in Dubai?"

## Troubleshooting

### API Key Issues

If you see an error about invalid API key:
1. Check that your `.env` file exists and contains the correct key
2. Verify the API key is active on OpenWeatherMap
3. Make sure there are no extra spaces in the `.env` file

### City Not Found

If a city isn't found:
- Check the spelling
- Try using the English name of the city
- For cities with common names, try adding the country (e.g., "Paris, FR")

### Import Errors

If you see import errors:
1. Make sure you're in the virtual environment (`venv`)
2. Reinstall dependencies: `pip install -r requirements.txt`
3. Check that you're using Python 3.10 or higher

## Development

### Adding New Features

You can extend this server by:
1. Adding more weather tools (forecast, historical data, etc.)
2. Supporting different weather APIs
3. Adding caching to reduce API calls
4. Adding unit tests

### Code Structure

- `weather_api.py`: All weather API logic (easy to swap providers)
- `server.py`: MCP protocol implementation (tool registration and handling)
- Error handling is centralized for easier maintenance

## API Rate Limits

The free tier of OpenWeatherMap allows:
- 60 calls per minute
- 1,000,000 calls per month

This is more than enough for personal use and testing.

## License

This project is for educational purposes. Feel free to modify and use it as you learn about MCP servers.

## Learn More

- [MCP Documentation](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [OpenWeatherMap API Docs](https://openweathermap.org/api)

## Contributing

This is a learning project! Feel free to:
- Add new features
- Improve error handling
- Add tests
- Enhance documentation

---

Built with Python and the MCP SDK to learn how AI assistants connect to real-world data.
