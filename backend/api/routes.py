"""
API Routes for Travel Agent API

This module contains all the API endpoints and route definitions.
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from core.auth import verify_firebase_token
from core.ai_services import ai_services
from api.auth_routes import auth_router
from api.weather_routes import weather_router
from api.weather_tools_routes import weather_tools_router
from api.hotel_tools_routes import hotel_tools_router

# Create API router instance
router = APIRouter()

# Include authentication routes
router.include_router(auth_router)

# Include weather routes
router.include_router(weather_router)

# Include weather tools routes for AI agent integration
router.include_router(weather_tools_router)

# Include hotel tools routes for AI agent integration
router.include_router(hotel_tools_router)

# Pydantic models for request/response
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    original_query: str
    grounded_info: Dict[str, Any]
    generated_response: str
    status: str
    models_used: Dict[str, str]

@router.get("/health")
async def health_check():
    """
    Health check endpoint to verify API status.
    Returns the current health status of the API.
    """
    return {"status": "ok", "message": "API is healthy"}

@router.get("/test")
async def test_endpoint():
    """
    Test endpoint to verify basic functionality.
    """
    return {
        "message": "Backend is working!",
        "timestamp": "2024-01-01T00:00:00Z",
        "status": "success"
    }

# Example of a protected endpoint (requires authentication)
@router.get("/protected")
async def protected_endpoint(user_id: str = Depends(verify_firebase_token)):
    """
    Example protected endpoint that requires Firebase authentication.
    This demonstrates how to use the auth dependency.
    """
    return {
        "message": "This is a protected endpoint",
        "user_id": user_id,
        "status": "authenticated"
    }

@router.post("/query", response_model=QueryResponse)
async def process_travel_query(request: QueryRequest):
    """
    Process a travel query using AI agent with weather tools.
    
    This endpoint automatically:
    1. Detects when weather information is needed for destinations
    2. Fetches current weather and forecasts for travel destinations
    3. Provides comprehensive travel recommendations with weather data
    
    Args:
        request: QueryRequest containing the user's travel query
        
    Returns:
        QueryResponse with agent's response including weather information
    """
    try:
        # Use AI agent with weather tools for comprehensive travel assistance
        agent_result = await ai_services.process_travel_query_with_agent(request.query)
        
        if agent_result.get("status") != "success":
            raise HTTPException(
                status_code=500,
                detail=f"Agent processing failed: {agent_result.get('error', 'Unknown error')}"
            )
        
        # Return agent response with weather integration
        return QueryResponse(
            original_query=request.query,
            grounded_info={
                "agent_used": True,
                "tools_available": agent_result.get("tools_available", []),
                "weather_integration": True,
                "analysis": "AI agent processed query with weather tools"
            },
            generated_response=agent_result["response"],
            status="success",
            models_used={
                "agent": "llama-3.3-70b-versatile-with-tools",
                "weather_tools": "openweathermap"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Query processing failed: {str(e)}"
        )

# Main /query endpoint now includes weather tools automatically

# Future endpoints can be added here for LangChain tools integration
# Example structure for future travel-related endpoints:
# @router.post("/search-flights")
# @router.get("/hotels")
# @router.post("/book-trip")
