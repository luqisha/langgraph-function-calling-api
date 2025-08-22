from datetime import datetime
import requests


def get_current_time() -> str:
    """Get the current time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_current_weather(city: str) -> str:
    """Get the current weather for a given city using Open-Meteo API.

    Args:
        city: The name of the city to get the weather for.
    Returns:
        A string with the weather in the given city.
    """

    timestamp = get_current_time()

    try:
        # First, get coordinates for the city using Open-Meteo Geocoding API
        geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
        geocoding_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geocoding_url, params=geocoding_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"Sorry, couldn't find {city}."

        # Get coordinates from geocoding response
        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        # Get weather data using Open-Meteo Weather API
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m",
            "timezone": "auto"
        }

        weather_response = requests.get(
            weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Extract weather information
        temperature = weather_data["current"]["temperature_2m"]
        humidity = weather_data["current"]["relative_humidity_2m"]

        return (
            f"The temperature in {city} is {temperature}°C "
            f"with a {humidity}% humidity as on {timestamp}."
        )

    except requests.RequestException as e:
        print(f"Error fetching weather data: {str(e)}")
        return f"Sorry, couldn't fetch weather data for the {city}."
