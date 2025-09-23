"""
Generation Service for Travel Agent API

This module handles response generation using Groq Llama 3.3 70B via LangChain.
It creates comprehensive travel responses based on grounded information.
"""

from typing import Dict, Any, Optional
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from core.config import GROQ_API_KEY

class GenerationService:
    """Service for generating travel responses using Groq Llama 3.3 70B"""
    
    def __init__(self):
        """Initialize the generation service with Groq LLM"""
        self.groq_api_key = GROQ_API_KEY
        self.groq_llm = None
        self.generation_chain = None
        
        if self.groq_api_key:
            self._initialize_groq()
        else:
            print("⚠️  Warning: GROQ_API_KEY not found. Generation will not work.")
    
    def _initialize_groq(self):
        """Initialize Groq LLM for generation"""
        try:
            self.groq_llm = ChatGroq(
                model="llama-3.3-70b-versatile",
                groq_api_key=self.groq_api_key,
                temperature=0.7
            )
            print("✅ Groq LLM initialized for generation")
            self._setup_generation_chain()
        except Exception as e:
            print(f"❌ Error initializing Groq: {str(e)}")
            self.groq_llm = None
    
    def _setup_generation_chain(self):
        """Setup the generation chain with enhanced prompt"""
        if not self.groq_llm:
            return
        
        generation_template = """
        You are an expert travel agent AI assistant. Based on the grounded travel information, provide a comprehensive and personalized travel response.

        Grounded Information:
        {grounded_analysis}

        Original Query:
        {original_query}

        Available Tools:
        You have access to weather tools to get current weather and forecasts for destinations, and hotel search tools to find accommodations.

        Please provide a comprehensive travel response that includes:

        1. **Personalized Recommendations**: Tailored suggestions based on the user's specific needs and preferences
        2. **Destination Insights**: Detailed information about the destination(s) mentioned
        3. **Weather Information**: Current conditions and forecasts (use weather tools when relevant)
        4. **Accommodation Options**: Hotel recommendations (use hotel search tools when relevant)
        5. **Practical Travel Tips**: Essential information for planning and execution
        6. **Budget Considerations**: Cost-effective suggestions and budget-friendly options
        7. **Best Time to Visit**: Optimal timing based on weather, events, and local conditions
        8. **Local Experiences**: Unique activities, dining, and cultural experiences
        9. **Transportation Options**: Getting around the destination
        10. **Safety & Health**: Important considerations and precautions
        11. **Next Steps**: Clear action items for the user to take

        Guidelines:
        - Be specific and actionable in your recommendations
        - Use a friendly, professional tone
        - Include relevant details that help with decision-making
        - Consider the user's travel purpose and preferences
        - Provide practical, implementable advice
        - If the user is asking about visiting a specific place, consider checking the weather for that location
        - If accommodation is needed, suggest using hotel search tools
        - Make the response helpful, detailed, and actionable for a travel agent

        Format your response in a clear, organized manner with appropriate sections and bullet points where helpful.
        """
        
        generation_prompt = PromptTemplate(
            input_variables=["grounded_analysis", "original_query"],
            template=generation_template
        )
        
        self.generation_chain = generation_prompt | self.groq_llm
        print("✅ Generation chain initialized")
    
    async def generate_response(self, grounded_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a comprehensive travel response based on grounded information
        
        Args:
            grounded_info: The grounded information from the grounding service
            
        Returns:
            Dict containing the generated response
        """
        if not self.generation_chain:
            return {
                "error": "Generation chain not configured",
                "generated_response": "Generation chain not available",
                "status": "error"
            }
        
        try:
            # Prepare the input for generation
            grounded_analysis = grounded_info.get('analysis', 'No analysis available')
            original_query = grounded_info.get('original_query', 'No query available')
            
            # Use LangChain chain for generation
            generation_response = self.generation_chain.invoke({
                "grounded_analysis": grounded_analysis,
                "original_query": original_query
            })
            
            # Extract text content from AIMessage or dict response
            if hasattr(generation_response, 'content'):
                generated_response = generation_response.content
            elif isinstance(generation_response, dict):
                generated_response = generation_response.get('text', str(generation_response))
            else:
                generated_response = str(generation_response)
            
            # Enhance the response with additional context
            enhanced_response = self._enhance_response(generated_response, grounded_info)
            
            return {
                "generated_response": enhanced_response,
                "raw_response": generated_response,
                "model_used": "llama-3.3-70b-versatile",
                "status": "success",
                "grounded_info_used": grounded_info
            }
                
        except Exception as e:
            return {
                "error": f"Generation failed: {str(e)}",
                "generated_response": "Generation failed",
                "status": "error"
            }
    
    def _enhance_response(self, response: str, grounded_info: Dict[str, Any]) -> str:
        """
        Enhance the generated response with additional context and formatting
        
        Args:
            response: The raw generated response
            grounded_info: The grounded information used for generation
            
        Returns:
            Enhanced response string
        """
        # Add destination-specific enhancements
        destinations = grounded_info.get('destinations', [])
        if destinations:
            dest_context = f"\n\n📍 **Destinations Focus**: {', '.join(destinations)}"
            response += dest_context
        
        # Add travel purpose context
        purposes = grounded_info.get('purpose', {}).get('purposes', [])
        if purposes:
            purpose_context = f"\n\n🎯 **Travel Purpose**: {', '.join(purposes)}"
            response += purpose_context
        
        # Add budget context if mentioned
        budget_info = grounded_info.get('budget', {})
        if budget_info.get('mentioned'):
            budget_context = "\n\n💰 **Budget Considerations**: Please consider your budget when making travel decisions."
            response += budget_context
        
        return response
    
    def generate_destination_specific_response(self, destination: str, query_type: str = "general") -> str:
        """
        Generate a destination-specific response template
        
        Args:
            destination: The destination name
            query_type: Type of query (weather, hotels, activities, etc.)
            
        Returns:
            Formatted response template
        """
        templates = {
            "weather": f"""
            🌤️ **Weather Information for {destination}**
            
            I'll help you get the most current weather information for {destination}. 
            Let me check the current conditions and forecast for your travel planning.
            """,
            "hotels": f"""
            🏨 **Hotel Search for {destination}**
            
            I'll help you find the best accommodation options in {destination}. 
            Let me search for hotels that match your preferences and budget.
            """,
            "activities": f"""
            🎯 **Activities & Experiences in {destination}**
            
            I'll help you discover the best things to do in {destination}. 
            Let me provide you with local insights and recommendations.
            """,
            "general": f"""
            🌍 **Travel Planning for {destination}**
            
            I'll help you plan your trip to {destination}. 
            Let me provide you with comprehensive travel information including weather, accommodations, and local insights.
            """
        }
        
        return templates.get(query_type, templates["general"])
    
    def is_available(self) -> bool:
        """Check if generation service is available"""
        return self.generation_chain is not None

# Global generation service instance
generation_service = GenerationService()
