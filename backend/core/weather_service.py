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
        
        # Format the response with complete data
        return {
            "status": "success",
            "message": f"Complete weather data retrieved for {location}",
            "location": {
                "city": data["name"],
                "country": data["sys"]["country"],
                "coordinates": {
                    "lat": data["coord"]["lat"],
                    "lon": data["coord"]["lon"]
                },
                "timezone": data.get("timezone", 0),
                "sunrise": data["sys"]["sunrise"],
                "sunset": data["sys"]["sunset"]
            },
            "current_weather": {
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "temp_min": data["main"]["temp_min"],
                "temp_max": data["main"]["temp_max"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "sea_level": data["main"].get("sea_level", 0),
                "grnd_level": data["main"].get("grnd_level", 0),
                "description": data["weather"][0]["description"],
                "main": data["weather"][0]["main"],
                "icon": data["weather"][0]["icon"],
                "wind_speed": data["wind"]["speed"],
                "wind_direction": data["wind"].get("deg", 0),
                "wind_gust": data["wind"].get("gust", 0),
                "clouds": data["clouds"]["all"],
                "visibility": data.get("visibility", 10000),
                "rain": data.get("rain", {}),
                "snow": data.get("snow", {})
            },
            "timestamp": data["dt"],
            "raw_data": data  # Include complete raw data for full access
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
            "units": "metric"
            # Remove cnt parameter to get complete 5-day forecast (40 data points)
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        print("API Response Status:", response.status_code)
        print("API Response Data Keys:", list(data.keys()) if isinstance(data, dict) else "Not a dict")
        print("Has 'list' key:", 'list' in data if isinstance(data, dict) else False)
        if 'list' in data:
            print("List length:", len(data['list']))
        
        # Format forecast data - return complete forecast
        forecast = []
        for item in data["list"]:
            print("Item:", item)
            forecast.append({
                "datetime": item["dt"],
                "datetime_txt": item["dt_txt"],
                "temperature": {
                    "min": item["main"]["temp_min"],
                    "max": item["main"]["temp_max"],
                    "current": item["main"]["temp"]
                },
                "humidity": item["main"]["humidity"],
                "pressure": item["main"]["pressure"],
                "description": item["weather"][0]["description"],
                "main": item["weather"][0]["main"],
                "icon": item["weather"][0]["icon"],
                "wind_speed": item["wind"]["speed"],
                "wind_direction": item["wind"].get("deg", 0),
                "clouds": item["clouds"]["all"],
                "visibility": item.get("visibility", 10000),
                "pop": item.get("pop", 0),  # Probability of precipitation
                "rain": item.get("rain", {}),
                "snow": item.get("snow", {})
            })
        
        
        return {
            "status": "success",
            "message": f"Complete weather forecast retrieved for {location}",
            "location": {
                "city": data["city"]["name"],
                "country": data["city"]["country"],
                "coordinates": {
                    "lat": data["city"]["coord"]["lat"],
                    "lon": data["city"]["coord"]["lon"]
                },
                "timezone": data["city"]["timezone"],
                "population": data["city"].get("population", 0)
            },
            "forecast": forecast,
            "forecast_count": len(forecast),
            "timestamp": data["list"][0]["dt"] if data["list"] else None,
            "raw_data": data  # Include complete raw data for full access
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
