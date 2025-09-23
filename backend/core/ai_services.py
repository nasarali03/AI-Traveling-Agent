"""
AI Services for Travel Agent API

This module handles AI model integrations using ONLY LangChain
for grounding with Gemini and generation with Groq.
"""

from typing import Dict, Any
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate
from core.config import GEMINI_API_KEY, GROQ_API_KEY
from core.weather_tool import weather_tools
from core.hotel_tool import hotel_tools

class AIServices:
    """AI services for grounding and generation using LangChain"""
    
    def __init__(self):
        """Initialize AI services with LangChain models only"""
        self.gemini_api_key = GEMINI_API_KEY
        self.groq_api_key = GROQ_API_KEY
        
        # Initialize Gemini LLM for grounding using LangChain
        if self.gemini_api_key:
            try:
                self.gemini_llm = ChatGoogleGenerativeAI(
                    model="gemini-2.0-flash",
                    google_api_key=self.gemini_api_key,
                    temperature=0.1
                )
                print("✅ Gemini LLM initialized for grounding via LangChain")
            except Exception as e:
                print(f"❌ Error initializing Gemini: {str(e)}")
                self.gemini_llm = None
        else:
            self.gemini_llm = None
            print("⚠️  Warning: GEMINI_API_KEY not found. Grounding will not work.")
        
        # Initialize Groq LLM for generation using LangChain
        if self.groq_api_key:
            try:
                self.groq_llm = ChatGroq(
                    model="llama-3.3-70b-versatile",
                    groq_api_key=self.groq_api_key,
                    temperature=0.7
                )
                print("✅ Groq LLM initialized for generation via LangChain")
            except Exception as e:
                print(f"❌ Error initializing Groq: {str(e)}")
                self.groq_llm = None
        else:
            self.groq_llm = None
            print("⚠️  Warning: GROQ_API_KEY not found. Generation will not work.")
        
        # Initialize LangChain chains
        self._setup_chains()
        
        # Initialize tools
        self.tools = weather_tools + hotel_tools
        print(f"✅ Weather tools initialized: {[tool.name for tool in weather_tools]}")
        print(f"✅ Hotel tools initialized: {[tool.name for tool in hotel_tools]}")
        print(f"✅ Total tools available: {[tool.name for tool in self.tools]}")
        
        # Initialize AI agent with tools
        self._setup_agent()
    
    def _setup_chains(self):
        """Setup LangChain chains for grounding and generation"""
        
        # Grounding chain template
        grounding_template = """
        Analyze this travel query and extract key information for grounding:
        
        Query: "{user_query}"
        
        Please extract and structure the following information:
        1. Destination(s) mentioned
        2. Travel dates (if any)
        3. Number of travelers
        4. Budget range (if mentioned)
        5. Travel preferences (business, leisure, adventure, etc.)
        6. Specific requirements or constraints
        7. Type of travel (flight, hotel, car rental, activities, etc.)
        
        Return the information in a structured format.
        """
        
        # Generation chain template
        generation_template = """
        Based on this grounded travel information, provide a comprehensive travel response:
        
        Grounded Information: {grounded_analysis}
        Original Query: {original_query}
        
        Available Tools: You have access to weather tools to get current weather and forecasts for destinations.
        
        Please provide:
        1. A personalized travel recommendation
        2. Specific suggestions for the destination
        3. Weather information if relevant to the destination
        4. Practical travel tips
        5. Any relevant warnings or considerations
        6. Next steps the user should take
        
        If the user is asking about visiting a specific place, consider checking the weather for that location.
        Make the response helpful, detailed, and actionable for a travel agent.
        """
        
        # Create grounding chain
        if self.gemini_llm:
            grounding_prompt = PromptTemplate(
                input_variables=["user_query"],
                template=grounding_template
            )
            
            self.grounding_chain = grounding_prompt | self.gemini_llm
        else:
            self.grounding_chain = None
        
        # Create generation chain
        if self.groq_llm:
            generation_prompt = PromptTemplate(
                input_variables=["grounded_analysis", "original_query"],
                template=generation_template
            )
            
            self.generation_chain = generation_prompt | self.groq_llm
            
        else:
            self.generation_chain = None
    
    def _setup_agent(self):
        """Setup AI agent with tools for travel assistance"""
        if not self.groq_llm:
            self.agent = None
            print("⚠️  Warning: Agent not initialized - Groq LLM not available")
            return
        
        try:
            # Create agent prompt template
            agent_prompt = ChatPromptTemplate.from_messages([
                ("system", """You are a helpful travel agent AI assistant. You help users plan their trips and provide comprehensive travel information.

You have access to these tools:
- current_weather: Get current weather conditions for a location
- weather_forecast: Get 5-day weather forecast for a location
- hotel_search: Search for hotels in a specific location with dates
- hotel_availability: Check availability for a specific hotel

When a user asks about visiting a place or planning a trip:
1. Use current_weather tool to get current weather for the destination
2. Use weather_forecast tool to get weather forecast for the destination
3. Use hotel_search tool to find accommodation options
4. Provide comprehensive travel recommendations including weather and hotel information
5. Give practical travel tips based on weather conditions and available accommodations
6. Suggest the best time to visit based on weather patterns and hotel availability

Always use the appropriate tools when users ask about destinations to provide complete travel information including weather and accommodation options."""),
                ("user", "{input}"),
                ("placeholder", "{agent_scratchpad}"),
            ])
            
            # Create the agent
            self.agent = create_tool_calling_agent(
                llm=self.groq_llm,
                tools=self.tools,
                prompt=agent_prompt
            )
            
            # Create agent executor
            self.agent_executor = AgentExecutor(
                agent=self.agent,
                tools=self.tools,
                verbose=True,
                handle_parsing_errors=True,
                max_iterations=3
            )
            
            print("✅ AI Agent with weather tools initialized successfully")
            print(f"🔧 Available tools: {[tool.name for tool in self.tools]}")
            
        except Exception as e:
            print(f"❌ Error initializing AI agent: {str(e)}")
            self.agent = None
            self.agent_executor = None
    
    async def ground_query_with_gemini(self, user_query: str) -> Dict[str, Any]:
        """
        Use Gemini 2.5 Flash with LangChain to ground the user query and extract relevant information.
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing grounded information and context
        """
        if not self.grounding_chain:
            return {
                "error": "Gemini grounding chain not configured",
                "grounded_info": {},
                "context": "No grounding available"
            }
        
        try:
            # Use LangChain chain for grounding
            grounded_response = self.grounding_chain.invoke({"user_query": user_query})
            
            # Extract text content from AIMessage or dict response
            if hasattr(grounded_response, 'content'):
                grounded_analysis = grounded_response.content
            elif isinstance(grounded_response, dict):
                grounded_analysis = grounded_response.get('text', str(grounded_response))
            else:
                grounded_analysis = str(grounded_response)
            
            return {
                "grounded_info": {
                    "original_query": user_query,
                    "analysis": grounded_analysis,
                    "model_used": "gemini-2.0-flash"
                },
                "context": "Query successfully grounded with Gemini via LangChain",
                "status": "success"
            }
            
        except Exception as e:
            return {
                "error": f"Gemini grounding failed: {str(e)}",
                "grounded_info": {},
                "context": "Grounding failed"
            }
    
    async def generate_response_with_groq(self, grounded_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Use Groq API with LangChain to generate a response based on grounded information.
        
        Args:
            grounded_info: The grounded information from Gemini
            
        Returns:
            Dict containing the generated response
        """
        if not self.generation_chain:
            return {
                "error": "Groq generation chain not configured",
                "generated_response": "Groq generation chain not available",
                "status": "error"
            }
        
        try:
            # Use LangChain chain for generation
            generation_response = self.generation_chain.invoke({
                "grounded_analysis": grounded_info.get('analysis', 'No analysis available'),
                "original_query": grounded_info.get('original_query', 'No query available')
            })
            
            # Extract text content from AIMessage or dict response
            if hasattr(generation_response, 'content'):
                generated_response = generation_response.content
            elif isinstance(generation_response, dict):
                generated_response = generation_response.get('text', str(generation_response))
            else:
                generated_response = str(generation_response)
            
            return {
                "generated_response": generated_response,
                "model_used": "llama-3.3-70b-versatile",
                "status": "success"
            }
                
        except Exception as e:
            return {
                "error": f"Groq generation failed: {str(e)}",
                "generated_response": "Generation failed",
                "status": "error"
            }
    
    def get_available_tools(self):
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
    
    async def process_travel_query_with_agent(self, user_query: str) -> Dict[str, Any]:
        """
        Process travel query using AI agent with weather tools
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing the agent's response with weather information
        """
        if not self.agent_executor:
            # Fallback to original processing if agent not available
            print("⚠️ Agent not available, falling back to original processing")
            return await self._fallback_processing(user_query)
        
        try:
            # Use the agent to process the query
            result = self.agent_executor.invoke({"input": user_query})
            
            # Check if the result contains an error
            if "error" in result or "Error" in str(result):
                print(f"⚠️ Agent execution had issues: {result}")
                # Fallback to original processing
                return await self._fallback_processing(user_query)
            
            return {
                "response": result.get("output", "No response generated"),
                "status": "success",
                "agent_used": True,
                "tools_available": [tool.name for tool in self.tools]
            }
            
        except Exception as e:
            print(f"⚠️ Agent failed, falling back: {str(e)}")
            # Fallback to original processing
            return await self._fallback_processing(user_query)
    
    async def _fallback_processing(self, user_query: str) -> Dict[str, Any]:
        """
        Fallback to original grounding and generation if agent fails
        """
        try:
            # Step 1: Ground the query with Gemini
            grounding_result = await self.ground_query_with_gemini(user_query)
            
            if grounding_result.get("status") != "success":
                return {
                    "error": f"Grounding failed: {grounding_result.get('error', 'Unknown error')}",
                    "response": "Failed to process query",
                    "status": "error"
                }
            
            # Step 2: Generate response with Groq
            generation_result = await self.generate_response_with_groq(grounding_result["grounded_info"])
            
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
                "fallback_used": True
            }
            
        except Exception as e:
            return {
                "error": f"Fallback processing failed: {str(e)}",
                "response": "Failed to process query",
                "status": "error"
            }

# Global AI services instance
ai_services = AIServices()
