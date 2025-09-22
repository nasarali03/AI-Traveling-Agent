"""
Simple Weather Service using OpenWeatherMap API
"""

import requests
import os
from typing import Dict, Any

# Get API key from environment
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

def get_current_weather(city: str, country_code: str = None) -> Dict[str, Any]:
    """
    Get current weather for a city using OpenWeatherMap API
    
    Args:
        city: City name
        country_code: Optional country code
        
    Returns:
        Dict containing weather information
    """
    if not WEATHER_API_KEY:
        return {
            "status": "error",
            "message": "Weather API key not configured. Please set WEATHER_API_KEY in your .env file"
        }
    
    try:
        # Build location string
        location = city
        if country_code:
            location = f"{city},{country_code}"
        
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
        
        # Format the response
        return {
            "status": "success",
            "message": f"Weather data retrieved for {location}",
            "location": {
                "city": data["name"],
                "country": data["sys"]["country"],
                "coordinates": {
                    "lat": data["coord"]["lat"],
                    "lon": data["coord"]["lon"]
                }
            },
            "current_weather": {
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"],
                "wind_speed": data["wind"]["speed"],
                "wind_direction": data["wind"].get("deg", 0)
            },
            "timestamp": data["dt"]
        }
        
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Failed to fetch weather data: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Weather service error: {str(e)}"
        }

def get_weather_forecast(city: str, country_code: str = None, days: int = 5) -> Dict[str, Any]:
    """
    Get weather forecast for a city using OpenWeatherMap API
    
    Args:
        city: City name
        country_code: Optional country code
        days: Number of forecast days (1-5)
        
    Returns:
        Dict containing forecast information
    """
    if not WEATHER_API_KEY:
        return {
            "status": "error",
            "message": "Weather API key not configured. Please set WEATHER_API_KEY in your .env file"
        }
    
    try:
        # Build location string
        location = city
        if country_code:
            location = f"{city},{country_code}"
        
        # Make API request to OpenWeatherMap
        url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {
            "q": location,
            "appid": WEATHER_API_KEY,
            "units": "metric",
            "cnt": days * 8  # 8 forecasts per day (3-hour intervals)
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Format forecast data
        forecast = []
        for item in data["list"]:
            forecast.append({
                "datetime": item["dt"],
                "temperature": {
                    "min": item["main"]["temp_min"],
                    "max": item["main"]["temp_max"],
                    "current": item["main"]["temp"]
                },
                "humidity": item["main"]["humidity"],
                "pressure": item["main"]["pressure"],
                "description": item["weather"][0]["description"],
                "icon": item["weather"][0]["icon"],
                "wind_speed": item["wind"]["speed"],
                "wind_direction": item["wind"].get("deg", 0)
            })
        
        return {
            "status": "success",
            "message": f"Weather forecast retrieved for {location}",
            "location": {
                "city": data["city"]["name"],
                "country": data["city"]["country"],
                "coordinates": {
                    "lat": data["city"]["coord"]["lat"],
                    "lon": data["city"]["coord"]["lon"]
                }
            },
            "forecast": forecast,
            "timestamp": data["list"][0]["dt"] if data["list"] else None
        }
        
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Failed to fetch weather forecast: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Weather forecast service error: {str(e)}"
        }
