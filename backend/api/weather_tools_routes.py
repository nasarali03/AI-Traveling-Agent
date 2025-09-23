"""
Weather Tools Routes for AI Agent Integration
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from core.ai_services import ai_services

# Create weather tools router
weather_tools_router = APIRouter(prefix="/weather-tools", tags=["Weather Tools"])

class ToolRequest(BaseModel):
    tool_name: str
    input: str

class ToolResponse(BaseModel):
    status: str
    message: str
    tool_name: str
    result: str

@weather_tools_router.get("/available")
async def get_available_weather_tools():
    """
    Get list of available weather tools
    """
    try:
        tools = ai_services.get_available_tools()
        tool_info = []
        for tool in tools:
            tool_info.append({
                "name": tool.name,
                "description": tool.description
            })
        
        return {
            "status": "success",
            "message": "Available weather tools retrieved",
            "tools": tool_info
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather tools: {str(e)}"
        )

@weather_tools_router.post("/execute", response_model=ToolResponse)
async def execute_weather_tool(request: ToolRequest):
    """
    Execute a specific weather tool
    """
    try:
        tool = ai_services.get_tool_by_name(request.tool_name)
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Weather tool '{request.tool_name}' not found"
            )
        
        # Execute the tool
        result = tool.func(request.input)
        
        return ToolResponse(
            status="success",
            message=f"Weather tool '{request.tool_name}' executed successfully",
            tool_name=request.tool_name,
            result=result
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to execute weather tool: {str(e)}"
        )

@weather_tools_router.get("/current/{location}")
async def get_current_weather_tool(location: str):
    """
    Get current weather using the LangChain tool
    """
    try:
        tool = ai_services.get_tool_by_name("current_weather")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Current weather tool not found"
            )
        
        result = tool.func(location)
        
        return {
            "status": "success",
            "message": f"Current weather retrieved for {location}",
            "location": location,
            "weather_info": result
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get current weather: {str(e)}"
        )

@weather_tools_router.get("/forecast/{location}")
async def get_weather_forecast_tool(location: str):
    """
    Get weather forecast using the LangChain tool
    """
    try:
        tool = ai_services.get_tool_by_name("weather_forecast")
        if not tool:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Weather forecast tool not found"
            )
        
        result = tool.func(location)
        
        return {
            "status": "success",
            "message": f"Weather forecast retrieved for {location}",
            "location": location,
            "forecast_info": result
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get weather forecast: {str(e)}"
        )
