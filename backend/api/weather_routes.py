"""
Weather routes for Travel Agent API

This module handles weather-related API endpoints using LangChain tools.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Optional
from core.weather_service import get_current_weather, get_weather_forecast
from core.auth import verify_firebase_token

# Create weather router
weather_router = APIRouter(prefix="/weather", tags=["Weather"])

# Pydantic models for request/response
class WeatherRequest(BaseModel):
    city: str
    country_code: Optional[str] = None

class WeatherForecastRequest(BaseModel):
    city: str
    country_code: Optional[str] = None
    days: int = 5

class WeatherResponse(BaseModel):
    status: str
    message: Optional[str] = None
    location: Optional[dict] = None
    current_weather: Optional[dict] = None
    forecast: Optional[list] = None
    timestamp: Optional[int] = None

@weather_router.get("/current", response_model=WeatherResponse)
async def get_current_weather_endpoint(
    city: str,
    country_code: Optional[str] = None
    # user_id: str = Depends(verify_firebase_token)  # Disabled for testing
):
    """
    Get current weather for a specific city
    """
    try:
        result = get_current_weather(city, country_code)
        
        if result["status"] == "error":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        
        return WeatherResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather data: {str(e)}"
        )

@weather_router.get("/forecast", response_model=WeatherResponse)
async def get_weather_forecast_endpoint(
    city: str,
    country_code: Optional[str] = None,
    days: int = 5
    # user_id: str = Depends(verify_firebase_token)  # Disabled for testing
):
    """
    Get weather forecast for a specific city
    """
    try:
        # Validate days parameter
        if days < 1 or days > 5:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Days parameter must be between 1 and 5"
            )
        
        result = get_weather_forecast(city, country_code, days)
        
        if result["status"] == "error":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        
        return WeatherResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather forecast: {str(e)}"
        )

@weather_router.post("/current", response_model=WeatherResponse)
async def get_current_weather_post(
    request: WeatherRequest
    # user_id: str = Depends(verify_firebase_token)  # Disabled for testing
):
    """
    Get current weather for a specific city (POST method)
    """
    try:
        result = get_current_weather(request.city, request.country_code)
        
        if result["status"] == "error":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        
        return WeatherResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather data: {str(e)}"
        )

@weather_router.post("/forecast", response_model=WeatherResponse)
async def get_weather_forecast_post(
    request: WeatherForecastRequest
    # user_id: str = Depends(verify_firebase_token)  # Disabled for testing
):
    """
    Get weather forecast for a specific city (POST method)
    """
    try:
        # Validate days parameter
        if request.days < 1 or request.days > 5:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Days parameter must be between 1 and 5"
            )
        
        result = get_weather_forecast(request.city, request.country_code, request.days)
        
        if result["status"] == "error":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        
        return WeatherResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather forecast: {str(e)}"
        )
