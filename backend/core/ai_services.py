"""
AI Services for Travel Agent API

This module orchestrates the modular AI services for comprehensive travel assistance.
It coordinates between grounding, generation, and agent services for optimal results.
"""

from typing import Dict, Any
from core.grounding_service import grounding_service
from core.generation_service import generation_service
from core.agent_service import agent_service

class AIServices:
    """Orchestrates modular AI services for comprehensive travel assistance"""
    
    def __init__(self):
        """Initialize AI services with modular architecture"""
        print("🚀 Initializing AI Services with modular architecture...")
        
        # Initialize modular services
        self.grounding_service = grounding_service
        self.generation_service = generation_service
        self.agent_service = agent_service
        
        # Service availability status
        self.services_status = {
            "grounding": self.grounding_service.is_available(),
            "generation": self.generation_service.is_available(),
            "agent": self.agent_service.is_available()
        }
        
        print(f"✅ Grounding Service: {'Available' if self.services_status['grounding'] else 'Unavailable'}")
        print(f"✅ Generation Service: {'Available' if self.services_status['generation'] else 'Unavailable'}")
        print(f"✅ Agent Service: {'Available' if self.services_status['agent'] else 'Unavailable'}")
        
        # Determine best processing method
        if self.services_status['agent']:
            self.primary_method = "agent"
            print("🎯 Primary method: AI Agent with tools")
        elif self.services_status['grounding'] and self.services_status['generation']:
            self.primary_method = "grounding_generation"
            print("🎯 Primary method: Grounding + Generation")
        else:
            self.primary_method = "fallback"
            print("⚠️  Fallback method: Basic processing")
    
    async def process_travel_query(self, user_query: str) -> Dict[str, Any]:
        """
        Process travel query using the best available method
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing the response and processing details
        """
        print(f"🔍 Processing query: {user_query[:50]}...")
        print(f"🎯 Using method: {self.primary_method}")
        
        try:
            if self.primary_method == "agent":
                # Use AI agent with tools (best option)
                result = await self.agent_service.process_travel_query(user_query)
                result["processing_method"] = "agent"
                return result
                
            elif self.primary_method == "grounding_generation":
                # Use grounding + generation (fallback)
                result = await self._process_with_grounding_generation(user_query)
                result["processing_method"] = "grounding_generation"
                return result
                
            else:
                # Basic fallback
                result = await self._process_basic_fallback(user_query)
                result["processing_method"] = "fallback"
                return result
                
        except Exception as e:
            print(f"❌ Error processing query: {str(e)}")
            return {
                "error": f"Processing failed: {str(e)}",
                "response": "I apologize, but I'm having trouble processing your request. Please try again.",
                "status": "error",
                "processing_method": "error"
            }
    
    async def _process_with_grounding_generation(self, user_query: str) -> Dict[str, Any]:
        """
        Process query using grounding + generation method
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing the response
        """
        try:
            # Step 1: Ground the query
            grounding_result = await self.grounding_service.ground_query(user_query)
            
            if grounding_result.get("status") != "success":
                return {
                    "error": f"Grounding failed: {grounding_result.get('error', 'Unknown error')}",
                    "response": "Failed to analyze your query",
                    "status": "error"
                }
            
            # Step 2: Generate response
            generation_result = await self.generation_service.generate_response(grounding_result["grounded_info"])
            
            if generation_result.get("status") != "success":
                return {
                    "error": f"Generation failed: {generation_result.get('error', 'Unknown error')}",
                    "response": "Failed to generate response",
                    "status": "error"
                }
            
            return {
                "response": generation_result["generated_response"],
                "status": "success",
                "grounding_used": True,
                "generation_used": True,
                "tools_available": self.agent_service.get_available_tools()
            }
            
        except Exception as e:
            return {
                "error": f"Grounding + Generation failed: {str(e)}",
                "response": "Failed to process query",
                "status": "error"
            }
    
    async def _process_basic_fallback(self, user_query: str) -> Dict[str, Any]:
        """
        Basic fallback processing when no AI services are available
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing a basic response
        """
        return {
            "response": f"I understand you're asking about: {user_query}. However, I'm currently unable to provide detailed travel assistance as my AI services are not fully configured. Please ensure your API keys are properly set up.",
            "status": "limited",
            "tools_available": self.agent_service.get_available_tools()
        }
    
    # Delegate methods to appropriate services
    async def ground_query_with_gemini(self, user_query: str) -> Dict[str, Any]:
        """Delegate to grounding service"""
        return await self.grounding_service.ground_query(user_query)
    
    async def generate_response_with_groq(self, grounded_info: Dict[str, Any]) -> Dict[str, Any]:
        """Delegate to generation service"""
        return await self.generation_service.generate_response(grounded_info)
    
    def get_available_tools(self):
        """Delegate to agent service"""
        return self.agent_service.get_available_tools()
    
    def get_tool_by_name(self, tool_name: str):
        """Delegate to agent service"""
        return self.agent_service.get_tool_by_name(tool_name)
    
    async def process_travel_query_with_agent(self, user_query: str) -> Dict[str, Any]:
        """Delegate to agent service"""
        return await self.agent_service.process_travel_query(user_query)
    
    def get_service_status(self) -> Dict[str, bool]:
        """Get status of all AI services"""
        return self.services_status
    
    def get_processing_method(self) -> str:
        """Get the current processing method"""
        return self.primary_method

# Global AI services instance
ai_services = AIServices()
 