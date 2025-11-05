"""
Weather API integration module for fetching real-time weather data.
Uses OpenWeatherMap API to get current weather information.
"""

import os
import requests
from typing import Dict, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class WeatherAPIError(Exception):
    """Custom exception for weather API errors."""
    pass


class WeatherAPI:
    """
    Weather API client for fetching weather data from OpenWeatherMap.
    """

    def __init__(self):
        """Initialize the Weather API client with API key from environment."""
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        if not self.api_key:
            raise WeatherAPIError(
                "OPENWEATHER_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )

        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city: str) -> Dict:
        """
        Fetch current weather data for a given city.

        Args:
            city: Name of the city to get weather for

        Returns:
            Dictionary containing weather information

        Raises:
            WeatherAPIError: If the API request fails
        """
        try:
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric"  # Use Celsius
            }

            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()

            # Extract and format relevant weather information
            weather_info = {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
                "pressure": data["main"]["pressure"]
            }

            return weather_info

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                raise WeatherAPIError(f"City '{city}' not found. Please check the spelling.")
            elif e.response.status_code == 401:
                raise WeatherAPIError("Invalid API key. Please check your OPENWEATHER_API_KEY.")
            else:
                raise WeatherAPIError(f"API error: {str(e)}")
        except requests.exceptions.RequestException as e:
            raise WeatherAPIError(f"Network error: {str(e)}")
        except (KeyError, ValueError) as e:
            raise WeatherAPIError(f"Error parsing weather data: {str(e)}")

    def format_weather_response(self, weather_data: Dict) -> str:
        """
        Format weather data into a conversational response.

        Args:
            weather_data: Dictionary containing weather information

        Returns:
            Formatted string with weather information
        """
        return (
            f"The weather in {weather_data['city']}, {weather_data['country']}:\n"
            f"🌡️ Temperature: {weather_data['temperature']:.1f}°C "
            f"(feels like {weather_data['feels_like']:.1f}°C)\n"
            f"☁️ Conditions: {weather_data['description'].capitalize()}\n"
            f"💨 Wind Speed: {weather_data['wind_speed']} m/s\n"
            f"💧 Humidity: {weather_data['humidity']}%\n"
            f"�� Pressure: {weather_data['pressure']} hPa"
        )
