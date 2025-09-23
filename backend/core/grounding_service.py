"""
Grounding Service for Travel Agent API

This module handles query grounding using Gemini 2.0 Flash via LangChain.
It extracts and structures travel-related information from user queries.
"""

from typing import Dict, Any, Optional
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from core.config import GEMINI_API_KEY

class GroundingService:
    """Service for grounding user queries using Gemini 2.0 Flash"""
    
    def __init__(self):
        """Initialize the grounding service with Gemini LLM"""
        self.gemini_api_key = GEMINI_API_KEY
        self.gemini_llm = None
        self.grounding_chain = None
        
        if self.gemini_api_key:
            self._initialize_gemini()
        else:
            print("⚠️  Warning: GEMINI_API_KEY not found. Grounding will not work.")
    
    def _initialize_gemini(self):
        """Initialize Gemini LLM for grounding"""
        try:
            self.gemini_llm = ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                google_api_key=self.gemini_api_key,
                temperature=0.1
            )
            print("✅ Gemini LLM initialized for grounding")
            self._setup_grounding_chain()
        except Exception as e:
            print(f"❌ Error initializing Gemini: {str(e)}")
            self.gemini_llm = None
    
    def _setup_grounding_chain(self):
        """Setup the grounding chain with enhanced prompt"""
        if not self.gemini_llm:
            return
        
        grounding_template = """
        You are an expert travel query analyzer. Analyze this travel query and extract comprehensive information for accurate travel planning.

        Query: "{user_query}"

        Extract and structure the following information:

        1. **Primary Destination(s)**: Main cities, countries, or regions mentioned
        2. **Travel Dates**: Specific dates, date ranges, or seasonal preferences
        3. **Travel Duration**: Length of stay (days, weeks, etc.)
        4. **Number of Travelers**: Adults, children, group size
        5. **Budget Information**: Price range, budget constraints, luxury level
        6. **Travel Purpose**: Business, leisure, adventure, cultural, romantic, family, etc.
        7. **Accommodation Preferences**: Hotel type, location preferences, amenities
        8. **Transportation Needs**: Flight requirements, car rental, local transport
        9. **Activities & Interests**: Sightseeing, dining, nightlife, outdoor activities, etc.
        10. **Special Requirements**: Accessibility, dietary restrictions, language needs
        11. **Weather Considerations**: Seasonal preferences, climate requirements
        12. **Travel Style**: Budget, mid-range, luxury, backpacking, etc.

        For each extracted item, provide:
        - Confidence level (high/medium/low)
        - Specific details if available
        - Inferred information based on context

        Return the analysis in a structured, detailed format that can be used for comprehensive travel planning.
        """
        
        grounding_prompt = PromptTemplate(
            input_variables=["user_query"],
            template=grounding_template
        )
        
        self.grounding_chain = grounding_prompt | self.gemini_llm
        print("✅ Grounding chain initialized")
    
    async def ground_query(self, user_query: str) -> Dict[str, Any]:
        """
        Ground a user query to extract structured travel information
        
        Args:
            user_query: The user's travel-related query
            
        Returns:
            Dict containing grounded information and analysis
        """
        if not self.grounding_chain:
            return {
                "error": "Grounding chain not configured",
                "grounded_info": {},
                "context": "No grounding available",
                "status": "error"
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
            
            # Parse the grounded analysis to extract key information
            parsed_info = self._parse_grounded_analysis(grounded_analysis, user_query)
            
            return {
                "grounded_info": parsed_info,
                "raw_analysis": grounded_analysis,
                "context": "Query successfully grounded with Gemini",
                "status": "success",
                "model_used": "gemini-2.0-flash"
            }
            
        except Exception as e:
            return {
                "error": f"Grounding failed: {str(e)}",
                "grounded_info": {},
                "context": "Grounding failed",
                "status": "error"
            }
    
    def _parse_grounded_analysis(self, analysis: str, original_query: str) -> Dict[str, Any]:
        """
        Parse the grounded analysis to extract structured information
        
        Args:
            analysis: The raw analysis from Gemini
            original_query: The original user query
            
        Returns:
            Dict containing parsed travel information
        """
        # This is a simplified parser - in production, you might want to use
        # more sophisticated parsing or even another LLM call to structure the data
        
        parsed_info = {
            "original_query": original_query,
            "analysis": analysis,
            "destinations": self._extract_destinations(analysis),
            "dates": self._extract_dates(analysis),
            "travelers": self._extract_travelers(analysis),
            "budget": self._extract_budget(analysis),
            "purpose": self._extract_purpose(analysis),
            "preferences": self._extract_preferences(analysis)
        }
        
        return parsed_info
    
    def _extract_destinations(self, analysis: str) -> list:
        """Extract destinations from analysis"""
        # Simple keyword extraction - can be enhanced
        destinations = []
        common_destinations = [
            "london", "paris", "tokyo", "new york", "dubai", "singapore", 
            "rome", "barcelona", "amsterdam", "berlin", "madrid", "istanbul",
            "bangkok", "sydney", "melbourne", "toronto", "vancouver", "mumbai",
            "delhi", "bangalore", "mumbai", "kolkata", "chennai", "hyderabad",
            "islamabad", "karachi", "lahore", "rawalpindi", "peshawar", "quetta"
        ]
        
        analysis_lower = analysis.lower()
        for dest in common_destinations:
            if dest in analysis_lower:
                destinations.append(dest.title())
        
        return destinations
    
    def _extract_dates(self, analysis: str) -> Dict[str, Any]:
        """Extract date information from analysis"""
        # Simple date extraction - can be enhanced with date parsing
        return {
            "mentioned": "dates" in analysis.lower() or "date" in analysis.lower(),
            "raw_text": analysis
        }
    
    def _extract_travelers(self, analysis: str) -> Dict[str, Any]:
        """Extract traveler information from analysis"""
        return {
            "mentioned": any(word in analysis.lower() for word in ["people", "travelers", "adults", "children", "family", "group"]),
            "raw_text": analysis
        }
    
    def _extract_budget(self, analysis: str) -> Dict[str, Any]:
        """Extract budget information from analysis"""
        return {
            "mentioned": any(word in analysis.lower() for word in ["budget", "price", "cost", "expensive", "cheap", "affordable"]),
            "raw_text": analysis
        }
    
    def _extract_purpose(self, analysis: str) -> Dict[str, Any]:
        """Extract travel purpose from analysis"""
        purposes = []
        purpose_keywords = {
            "business": ["business", "work", "meeting", "conference"],
            "leisure": ["vacation", "holiday", "leisure", "relax"],
            "adventure": ["adventure", "hiking", "trekking", "outdoor"],
            "cultural": ["culture", "museum", "history", "heritage"],
            "romantic": ["honeymoon", "romantic", "couple", "anniversary"]
        }
        
        analysis_lower = analysis.lower()
        for purpose, keywords in purpose_keywords.items():
            if any(keyword in analysis_lower for keyword in keywords):
                purposes.append(purpose)
        
        return {
            "purposes": purposes,
            "raw_text": analysis
        }
    
    def _extract_preferences(self, analysis: str) -> Dict[str, Any]:
        """Extract travel preferences from analysis"""
        return {
            "accommodation": "hotel" in analysis.lower() or "accommodation" in analysis.lower(),
            "transportation": any(word in analysis.lower() for word in ["flight", "car", "train", "bus"]),
            "activities": any(word in analysis.lower() for word in ["sightseeing", "restaurant", "shopping", "beach"]),
            "raw_text": analysis
        }
    
    def is_available(self) -> bool:
        """Check if grounding service is available"""
        return self.grounding_chain is not None

# Global grounding service instance
grounding_service = GroundingService()
