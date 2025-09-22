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

# Create API router instance
router = APIRouter()

# Include authentication routes
router.include_router(auth_router)

# Include weather routes
router.include_router(weather_router)

# Tools routes removed - using simple weather service instead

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
    Process a travel query using AI grounding and generation.
    
    This endpoint:
    1. Uses Gemini 2.5 Flash via LangChain to ground the user query
    2. Uses Groq API via LangChain to generate a comprehensive response
    
    Args:
        request: QueryRequest containing only the user's travel query
        
    Returns:
        QueryResponse with grounded info and generated response
    """
    try:
        # Step 1: Ground the query with Gemini
        grounding_result = await ai_services.ground_query_with_gemini(request.query)
        
        if grounding_result.get("status") != "success":
            raise HTTPException(
                status_code=500,
                detail=f"Grounding failed: {grounding_result.get('error', 'Unknown error')}"
            )
        
        # Step 2: Generate response with Groq
        generation_result = await ai_services.generate_response_with_groq(grounding_result["grounded_info"])
        
        if generation_result.get("status") != "success":
            raise HTTPException(
                status_code=500,
                detail=f"Generation failed: {generation_result.get('error', 'Unknown error')}"
            )
        
        # Return combined response
        return QueryResponse(
            original_query=request.query,
            grounded_info=grounding_result["grounded_info"],
            generated_response=generation_result["generated_response"],
            status="success",
            models_used={
                "grounding": "gemini-2.0-flash",
                "generation": "llama-3.3-70b-versatile"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Query processing failed: {str(e)}"
        )

# Future endpoints can be added here for LangChain tools integration
# Example structure for future travel-related endpoints:
# @router.post("/search-flights")
# @router.get("/hotels")
# @router.post("/book-trip")
