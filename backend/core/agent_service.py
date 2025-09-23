"""
Agent Service for Travel Agent API

This module handles AI agent orchestration with tools for comprehensive travel assistance.
It coordinates between grounding, generation, and tool usage for optimal travel planning.
"""

from typing import Dict, Any, List, Optional
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from core.config import GROQ_API_KEY
from core.weather_tool import weather_tools
from core.hotel_tool import hotel_tools
from core.grounding_service import grounding_service
from core.generation_service import generation_service

class AgentService:
    """Service for AI agent orchestration with travel tools"""
    
    def __init__(self):
        """Initialize the agent service with tools and LLM"""
        self.groq_api_key = GROQ_API_KEY
        self.groq_llm = None
        self.agent = None
        self.agent_executor = None
        self.tools = []
        
        # Initialize tools
        self.tools = weather_tools + hotel_tools
        print(f"✅ Weather tools loaded: {[tool.name for tool in weather_tools]}")
        print(f"✅ Hotel tools loaded: {[tool.name for tool in hotel_tools]}")
        print(f"✅ Total tools available: {[tool.name for tool in self.tools]}")
        
        if self.groq_api_key:
            self._initialize_groq()
            self._setup_agent()
        else:
            print("⚠️  Warning: GROQ_API_KEY not found. Agent will not work.")
    
    def _initialize_groq(self):
        """Initialize Groq LLM for agent"""
        try:
            self.groq_llm = ChatGroq(
                model="llama-3.3-70b-versatile",
                groq_api_key=self.groq_api_key,
                temperature=0.7
            )
            print("✅ Groq LLM initialized for agent")
        except Exception as e:
            print(f"❌ Error initializing Groq: {str(e)}")
            self.groq_llm = None
    
    def _setup_agent(self):
        """Setup AI agent with enhanced prompt for travel assistance"""
        if not self.groq_llm:
            print("⚠️  Warning: Agent not initialized - Groq LLM not available")
            return
        
        try:
            # Create enhanced agent prompt template
            agent_prompt = ChatPromptTemplate.from_messages([
                ("system", """You are an expert travel agent AI assistant with access to real-time data and tools. You help users plan comprehensive trips and provide detailed travel information.

**Your Capabilities:**
- Get real-time weather data for any destination
- Search for hotels and accommodations
- Provide travel recommendations and insights
- Help with trip planning and logistics

**Available Tools:**
- current_weather: Get current weather conditions for a location
- weather_forecast: Get 5-day weather forecast for a location  
- hotel_search: Search for hotels in a specific location with dates
- hotel_details: Get detailed information about a specific hotel
- hotel_search_by_coordinates: Search for hotels by coordinates

**Your Process:**
1. **Analyze the Query**: Understand what the user is asking for
2. **Use Appropriate Tools**: Automatically use weather tools for destinations, hotel tools for accommodation needs
3. **Provide Comprehensive Information**: Combine tool data with your knowledge
4. **Give Actionable Advice**: Provide specific, implementable recommendations

**Guidelines:**
- Always use weather tools when users ask about visiting a place or planning a trip
- Use hotel search tools when accommodation is mentioned or needed
- Provide specific, actionable recommendations
- Include practical travel tips based on weather and local conditions
- Be proactive in using tools to get real-time data
- Combine tool results with your travel expertise
- Format responses clearly with appropriate sections and bullet points

**Example Interactions:**
- "Plan a trip to London" → Use weather tools for London, then provide comprehensive travel advice
- "What's the weather in Tokyo?" → Use current_weather tool for Tokyo
- "Find hotels in Paris" → Use hotel_search tool for Paris
- "I'm visiting New York in December" → Use weather_forecast for December in NYC, then provide seasonal advice

Remember: You have access to real-time data through tools. Use them proactively to provide the most accurate and helpful travel information."""),
                ("user", "{input}"),
                ("placeholder", "{agent_scratchpad}"),
            ])
            
            # Create the agent
            self.agent = create_tool_calling_agent(
                llm=self.groq_llm,
                tools=self.tools,
                prompt=agent_prompt
            )
            
            # Create agent executor with enhanced configuration
            self.agent_executor = AgentExecutor(
                agent=self.agent,
                tools=self.tools,
                verbose=True,
                handle_parsing_errors=True,
                max_iterations=5,  # Increased for more comprehensive responses
                return_intermediate_steps=True,  # Get tool usage details
                early_stopping_method="generate"  # Better stopping criteria
            )
            
            print("✅ AI Agent with travel tools initialized successfully")
            print(f"🔧 Available tools: {[tool.name for tool in self.tools]}")
            
        except Exception as e:
            print(f"❌ Error initializing AI agent: {str(e)}")
            self.agent = None
            self.agent_executor = None
    
    async def process_travel_query(self, user_query: str) -> Dict[str, Any]:
        """
        Process travel query using AI agent with tools
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing the agent's response with tool data
        """
        if not self.agent_executor:
            # Fallback to grounding + generation if agent not available
            print("⚠️ Agent not available, falling back to grounding + generation")
            return await self._fallback_processing(user_query)
        
        try:
            # Use the agent to process the query
            result = self.agent_executor.invoke({"input": user_query})
            
            # Extract response and tool usage information
            response = result.get("output", "No response generated")
            intermediate_steps = result.get("intermediate_steps", [])
            
            # Check if the result contains an error
            if "error" in result or "Error" in str(result):
                print(f"⚠️ Agent execution had issues: {result}")
                # Fallback to grounding + generation
                return await self._fallback_processing(user_query)
            
            # Enhance response with tool usage information
            enhanced_response = self._enhance_response_with_tool_info(response, intermediate_steps)
            
            return {
                "response": enhanced_response,
                "status": "success",
                "agent_used": True,
                "tools_used": self._extract_tools_used(intermediate_steps),
                "tool_details": intermediate_steps,
                "fallback_used": False
            }
            
        except Exception as e:
            print(f"⚠️ Agent failed, falling back: {str(e)}")
            # Fallback to grounding + generation
            return await self._fallback_processing(user_query)
    
    async def _fallback_processing(self, user_query: str) -> Dict[str, Any]:
        """
        Fallback to grounding + generation if agent fails
        """
        try:
            # Step 1: Ground the query
            grounding_result = await grounding_service.ground_query(user_query)
            
            if grounding_result.get("status") != "success":
                return {
                    "error": f"Grounding failed: {grounding_result.get('error', 'Unknown error')}",
                    "response": "Failed to process query",
                    "status": "error"
                }
            
            # Step 2: Generate response
            generation_result = await generation_service.generate_response(grounding_result["grounded_info"])
            
            if generation_result.get("status") != "success":
                return {
                    "error": f"Generation failed: {generation_result.get('error', 'Unknown error')}",
                    "response": "Failed to process query",
                    "status": "error"
                }
            
            return {
                "response": generation_result["generated_response"],
                "status": "success",
                "agent_used": False,
                "fallback_used": True,
                "grounding_used": True,
                "generation_used": True
            }
            
        except Exception as e:
            return {
                "error": f"Fallback processing failed: {str(e)}",
                "response": "Failed to process query",
                "status": "error"
            }
    
    def _enhance_response_with_tool_info(self, response: str, tool_steps: List) -> str:
        """
        Enhance response with information about tools used
        
        Args:
            response: The agent's response
            tool_steps: List of tool usage steps
            
        Returns:
            Enhanced response with tool information
        """
        if not tool_steps:
            return response
        
        # Add tool usage information
        tool_info = "\n\n🔧 **Data Sources Used:**\n"
        for step in tool_steps:
            if len(step) >= 2:
                tool_name = step[0].tool if hasattr(step[0], 'tool') else 'Unknown Tool'
                tool_result = step[1] if isinstance(step[1], str) else str(step[1])
                tool_info += f"- {tool_name}: {tool_result[:100]}...\n"
        
        return response + tool_info
    
    def _extract_tools_used(self, tool_steps: List) -> List[str]:
        """
        Extract list of tools used from intermediate steps
        
        Args:
            tool_steps: List of tool usage steps
            
        Returns:
            List of tool names used
        """
        tools_used = []
        for step in tool_steps:
            if len(step) >= 1 and hasattr(step[0], 'tool'):
                tools_used.append(step[0].tool)
        return tools_used
    
    def get_available_tools(self) -> List:
        """
        Get list of available tools for the AI agent
        
        Returns:
            List of LangChain tools
        """
        return self.tools
    
    def get_tool_by_name(self, tool_name: str):
        """
        Get a specific tool by name
        
        Args:
            tool_name: Name of the tool to retrieve
            
        Returns:
            Tool object or None if not found
        """
        for tool in self.tools:
            if tool.name == tool_name:
                return tool
        return None
    
    def is_available(self) -> bool:
        """Check if agent service is available"""
        return self.agent_executor is not None

# Global agent service instance
agent_service = AgentService()
