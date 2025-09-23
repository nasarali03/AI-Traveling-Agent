"""
LangChain Weather Tool for AI Agent Integration
"""

from langchain.tools import Tool
import requests
import os
from typing import Dict, Any

# Get API key from environment
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

def fetch_current_weather(location: str) -> str:
    """
    Fetch current weather for a location
    
    Args:
        location: City name or "City, Country" format
        
    Returns:
        Formatted weather information string
    """
    if not WEATHER_API_KEY:
        return "Weather API key not configured. Please set WEATHER_API_KEY in your .env file"
    
    try:
        # Make API request to OpenWeatherMap
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": location,
            "appid": WEATHER_API_KEY,
            "units": "metric"  # Celsius
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Format the response for AI agent
        weather_info = f"""
Current Weather for {data['name']}, {data['sys']['country']}:
- Temperature: {data['main']['temp']}°C (feels like {data['main']['feels_like']}°C)
- Weather: {data['weather'][0]['description'].title()}
- Humidity: {data['main']['humidity']}%
- Pressure: {data['main']['pressure']} hPa
- Wind: {data['wind']['speed']} m/s
- Visibility: {data.get('visibility', 'N/A')} meters
- Cloudiness: {data['clouds']['all']}%
"""
        
        return weather_info.strip()
        
    except requests.exceptions.RequestException as e:
        return f"Failed to fetch weather data: {str(e)}"
    except Exception as e:
        return f"Weather service error: {str(e)}"

def fetch_weather_forecast(location: str) -> str:
    """
    Fetch 5-day weather forecast for a location
    
    Args:
        location: City name or "City, Country" format
        
    Returns:
        Formatted forecast information string
    """
    if not WEATHER_API_KEY:
        return "Weather API key not configured. Please set WEATHER_API_KEY in your .env file"
    
    try:
        # Make API request to OpenWeatherMap
        url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {
            "q": location,
            "appid": WEATHER_API_KEY,
            "units": "metric"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Format the forecast for AI agent
        forecast_info = f"Weather Forecast for {data['city']['name']}, {data['city']['country']}:\n\n"
        
        # Group by day and show daily summary
        daily_forecasts = {}
        for item in data['list']:
            date = item['dt_txt'].split(' ')[0]  # Get date part
            if date not in daily_forecasts:
                daily_forecasts[date] = {
                    'temps': [],
                    'descriptions': [],
                    'humidity': [],
                    'wind': []
                }
            
            daily_forecasts[date]['temps'].append(item['main']['temp'])
            daily_forecasts[date]['descriptions'].append(item['weather'][0]['description'])
            daily_forecasts[date]['humidity'].append(item['main']['humidity'])
            daily_forecasts[date]['wind'].append(item['wind']['speed'])
        
        # Format daily summaries
        for date, data in daily_forecasts.items():
            min_temp = min(data['temps'])
            max_temp = max(data['temps'])
            avg_humidity = sum(data['humidity']) / len(data['humidity'])
            avg_wind = sum(data['wind']) / len(data['wind'])
            main_weather = max(set(data['descriptions']), key=data['descriptions'].count)
            
            forecast_info += f"{date}: {main_weather.title()} | {min_temp:.1f}°C - {max_temp:.1f}°C | Humidity: {avg_humidity:.0f}% | Wind: {avg_wind:.1f} m/s\n"
        
        return forecast_info.strip()
        
    except requests.exceptions.RequestException as e:
        return f"Failed to fetch weather forecast: {str(e)}"
    except Exception as e:
        return f"Weather forecast service error: {str(e)}"

# Create LangChain tools
weather_tool = Tool(
    name="current_weather",
    func=fetch_current_weather,
    description="Get current weather conditions for a specific location. Input should be city name or 'City, Country' format."
)

weather_forecast_tool = Tool(
    name="weather_forecast", 
    func=fetch_weather_forecast,
    description="Get 5-day weather forecast for a specific location. Input should be city name or 'City, Country' format."
)

# List of available weather tools
weather_tools = [weather_tool, weather_forecast_tool]
