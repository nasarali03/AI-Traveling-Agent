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
from core.config import GEMINI_API_KEY, GROQ_API_KEY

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
        
        Please provide:
        1. A personalized travel recommendation
        2. Specific suggestions for the destination
        3. Practical travel tips
        4. Any relevant warnings or considerations
        5. Next steps the user should take
        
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

# Global AI services instance
ai_services = AIServices()
