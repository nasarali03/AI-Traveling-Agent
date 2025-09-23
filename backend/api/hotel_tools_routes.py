"""
Hotel Tools Routes for AI Agent Integration
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from core.ai_services import ai_services

# Create hotel tools router
hotel_tools_router = APIRouter(prefix="/hotel-tools", tags=["Hotel Tools"])

class HotelSearchRequest(BaseModel):
    location: str
    checkin_date: Optional[str] = None
    checkout_date: Optional[str] = None
    adults: int = 2
    rooms: int = 1
    currency: str = "USD"

class HotelDetailsRequest(BaseModel):
    hotel_id: str

class HotelSearchByCoordinatesRequest(BaseModel):
    latitude: float
    longitude: float
    checkin_date: Optional[str] = None
    checkout_date: Optional[str] = None
    adults: int = 2
    rooms: int = 1
    currency: str = "USD"

class ToolResponse(BaseModel):
    status: str
    message: str
    tool_name: str
    result: str

@hotel_tools_router.get("/available")
async def get_available_hotel_tools():
    """
    Get list of available hotel tools
    """
    try:
        tools = ai_services.get_available_tools()
        hotel_tools = [tool for tool in tools if "hotel" in tool.name]
        tool_info = []
        for tool in hotel_tools:
            tool_info.append({
                "name": tool.name,
                "description": tool.description
            })
        
        return {
            "status": "success",
            "message": "Available hotel tools retrieved",
            "tools": tool_info
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get hotel tools: {str(e)}"
        )

@hotel_tools_router.post("/search", response_model=ToolResponse)
async def search_hotels_tool(request: HotelSearchRequest):
    """
    Search for hotels using the LangChain tool
    """
    try:
        tool = ai_services.get_tool_by_name("hotel_search")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hotel search tool not found"
            )
        
        # Build input string for the tool
        input_str = f"{request.location}"
        if request.checkin_date:
            input_str += f", {request.checkin_date}"
        if request.checkout_date:
            input_str += f", {request.checkout_date}"
        input_str += f", {request.adults}, {request.rooms}, {request.currency}"
        
        result = tool.func(input_str)
        
        return ToolResponse(
            status="success",
            message=f"Hotel search completed for {request.location}",
            tool_name="hotel_search",
            result=result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to search hotels: {str(e)}"
        )

@hotel_tools_router.post("/details", response_model=ToolResponse)
async def get_hotel_details(request: HotelDetailsRequest):
    """
    Get detailed information about a specific hotel
    """
    try:
        tool = ai_services.get_tool_by_name("hotel_details")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hotel details tool not found"
            )
        
        result = tool.func(request.hotel_id)
        
        return ToolResponse(
            status="success",
            message=f"Hotel details retrieved for hotel {request.hotel_id}",
            tool_name="hotel_details",
            result=result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get hotel details: {str(e)}"
        )

@hotel_tools_router.post("/search-by-coordinates", response_model=ToolResponse)
async def search_hotels_by_coordinates(request: HotelSearchByCoordinatesRequest):
    """
    Search for hotels by coordinates
    """
    try:
        tool = ai_services.get_tool_by_name("hotel_search_by_coordinates")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hotel search by coordinates tool not found"
            )
        
        # Build input string for the tool
        input_str = f"{request.latitude}, {request.longitude}"
        if request.checkin_date:
            input_str += f", {request.checkin_date}"
        if request.checkout_date:
            input_str += f", {request.checkout_date}"
        input_str += f", {request.adults}, {request.rooms}, {request.currency}"
        
        result = tool.func(input_str)
        
        return ToolResponse(
            status="success",
            message=f"Hotel search completed for coordinates ({request.latitude}, {request.longitude})",
            tool_name="hotel_search_by_coordinates",
            result=result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to search hotels by coordinates: {str(e)}"
        )

@hotel_tools_router.get("/search/{location}")
async def search_hotels_simple(location: str, checkin: Optional[str] = None, checkout: Optional[str] = None):
    """
    Simple hotel search endpoint
    """
    try:
        tool = ai_services.get_tool_by_name("hotel_search")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hotel search tool not found"
            )
        
        # Build input string
        input_str = location
        if checkin:
            input_str += f", {checkin}"
        if checkout:
            input_str += f", {checkout}"
        
        result = tool.func(input_str)
        
        return {
            "status": "success",
            "message": f"Hotel search completed for {location}",
            "location": location,
            "hotel_results": result
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to search hotels: {str(e)}"
        )
