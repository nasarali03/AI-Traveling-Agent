"""
LangChain Hotel Search Tool using RapidAPI
"""

from langchain.tools import Tool
import requests
import os
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from core.config import RAPIDAPI_KEY, RAPIDAPI_HOST
import json

def search_hotels(
    location: str,
    checkin_date: str = None,
    checkout_date: str = None,
    adults: int = 2,
    rooms: int = 1,
    currency: str = "USD"
) -> str:
    """
    Search for hotels using multiple API providers with fallback
    
    Args:
        location: City name or location
        checkin_date: Check-in date (YYYY-MM-DD)
        checkout_date: Check-out date (YYYY-MM-DD)
        adults: Number of adults
        rooms: Number of rooms
        currency: Currency code (USD, EUR, etc.)
        
    Returns:
        Formatted hotel search results
    """
    if not RAPIDAPI_KEY:
        return "Hotel search API not configured. Please set RAPIDAPI_KEY in your .env file"
    
    # Set default dates if not provided
    if not checkin_date:
        checkin_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
    if not checkout_date:
        checkout_date = (datetime.now() + timedelta(days=9)).strftime("%Y-%m-%d")
    
    # Try RapidAPI hotel providers
    apis_to_try = [
        _search_hotels_booking_com,
        _search_hotels_expedia,
        _search_hotels_hotels_com
    ]
    
    for api_func in apis_to_try:
        try:
            result = api_func(location, checkin_date, checkout_date, adults, rooms, currency)
            if result and "No hotels found" not in result and "Failed to search" not in result:
                return result
        except Exception as e:
            continue
    
    # If all APIs fail, return empty response
    return f"No hotel data available for {location} from {checkin_date} to {checkout_date}. Please try again later."

def _search_hotels_booking_com(location: str, checkin_date: str, checkout_date: str, adults: int, rooms: int, currency: str) -> str:
    """Search hotels using Booking.com API via RapidAPI"""
    try:
        url = "https://booking-com.p.rapidapi.com/v1/hotels/search"
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": "booking-com.p.rapidapi.com"
        }
        
        params = {
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "query": location,
            "sort_order": "RELEVANCE"
        }
        
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        return _format_hotel_results(data, location, checkin_date, checkout_date, "Booking.com", currency)
        
    except Exception as e:
        raise Exception(f"Booking.com API error: {str(e)}")

def _search_hotels_expedia(location: str, checkin_date: str, checkout_date: str, adults: int, rooms: int, currency: str) -> str:
    """Search hotels using Expedia API via RapidAPI"""
    try:
        url = "https://expedia13.p.rapidapi.com/v1/hotels/search"
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": "expedia13.p.rapidapi.com"
        }
        
        params = {
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "query": location
        }
        
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        return _format_hotel_results(data, location, checkin_date, checkout_date, "Expedia", currency)
        
    except Exception as e:
        raise Exception(f"Expedia API error: {str(e)}")

def _search_hotels_hotels_com(location: str, checkin_date: str, checkout_date: str, adults: int, rooms: int, currency: str) -> str:
    """Search hotels using Hotels.com API via RapidAPI (original implementation)"""
    try:
        url = "https://hotels-com-provider.p.rapidapi.com/v1/hotels/search"
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": RAPIDAPI_HOST
        }
        
        params = {
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "query": location,
            "sort_order": "RELEVANCE"
        }
        
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        return _format_hotel_results(data, location, checkin_date, checkout_date, "Hotels.com", currency)
        
    except Exception as e:
        raise Exception(f"Hotels.com API error: {str(e)}")

def _format_hotel_results(data: dict, location: str, checkin_date: str, checkout_date: str, provider: str, currency: str = "USD") -> str:
    """Format hotel results from any API provider"""
    # Try different response structures
    hotels = []
    if "results" in data and data["results"]:
        hotels = data["results"]
    elif "hotels" in data and data["hotels"]:
        hotels = data["hotels"]
    elif "data" in data and "hotels" in data["data"]:
        hotels = data["data"]["hotels"]
    elif isinstance(data, list):
        hotels = data
    
    if not hotels:
        return f"No hotels found for {location} from {checkin_date} to {checkout_date}"
    
    result = f"🏨 Hotel Search Results for {location} ({checkin_date} to {checkout_date}) via {provider}:\n\n"
    
    for i, hotel in enumerate(hotels[:5], 1):  # Show top 5 results
        result += f"{i}. **{hotel.get('name', 'Unknown Hotel')}**\n"
        
        # Rating information
        if 'rating' in hotel:
            result += f"   - Rating: {hotel['rating']}/10\n"
        elif 'star_rating' in hotel:
            result += f"   - Star Rating: {hotel['star_rating']}/5\n"
        
        # Price information
        if 'price' in hotel and hotel['price']:
            price_info = hotel['price']
            if 'total' in price_info:
                result += f"   - Price: {price_info['total']} {currency}\n"
            elif 'amount' in price_info:
                result += f"   - Price: {price_info['amount']} {currency}\n"
            elif isinstance(price_info, (int, float)):
                result += f"   - Price: {price_info} {currency}\n"
        
        # Location information
        if 'address' in hotel:
            result += f"   - Address: {hotel['address']}\n"
        elif 'location' in hotel and hotel['location']:
            location_info = hotel['location']
            if 'address' in location_info:
                result += f"   - Address: {location_info['address']}\n"
        
        # Amenities/Facilities
        if 'amenities' in hotel and hotel['amenities']:
            amenities = hotel['amenities'][:3]  # Show first 3 amenities
            result += f"   - Amenities: {', '.join(amenities)}\n"
        elif 'facilities' in hotel and hotel['facilities']:
            facilities = hotel['facilities'][:3]
            result += f"   - Facilities: {', '.join(facilities)}\n"
        
        # Hotel ID for future reference
        if 'id' in hotel:
            result += f"   - Hotel ID: {hotel['id']}\n"
        
        # Booking URL if available
        if 'url' in hotel:
            result += f"   - Booking URL: {hotel['url']}\n"
        elif 'booking_url' in hotel:
            result += f"   - Booking URL: {hotel['booking_url']}\n"
        
        result += "\n"
    
    return result.strip()

def get_hotel_details(hotel_id: str) -> str:
    """
    Get detailed information about a specific hotel
    
    Args:
        hotel_id: Hotel ID from search results
        
    Returns:
        Formatted hotel details
    """
    if not RAPIDAPI_KEY:
        return "Hotel details API not configured. Please set RAPIDAPI_KEY in your .env file"
    
    try:
        # RapidAPI Hotels.com details endpoint
        url = f"https://hotels-com-provider.p.rapidapi.com/v1/hotels/details"
        
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": RAPIDAPI_HOST
        }
        
        params = {
            "hotel_id": hotel_id
        }
        
        # Make API request
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        
        # Format hotel details
        if "hotel" in data:
            hotel = data["hotel"]
            result = f"🏨 Hotel Details for {hotel.get('name', 'Unknown Hotel')}:\n\n"
            
            # Basic information
            if 'description' in hotel:
                result += f"Description: {hotel['description']}\n\n"
            
            if 'rating' in hotel:
                result += f"Rating: {hotel['rating']}/10\n"
            
            if 'address' in hotel:
                result += f"Address: {hotel['address']}\n"
            
            # Amenities
            if 'amenities' in hotel and hotel['amenities']:
                result += f"\nAmenities:\n"
                for amenity in hotel['amenities']:
                    result += f"- {amenity}\n"
            
            # Contact information
            if 'phone' in hotel:
                result += f"\nPhone: {hotel['phone']}\n"
            
            if 'email' in hotel:
                result += f"Email: {hotel['email']}\n"
            
            return result.strip()
        else:
            return f"Hotel details retrieved for ID {hotel_id}, but no detailed information available"
            
    except requests.exceptions.RequestException as e:
        return f"Failed to get hotel details: {str(e)}"
    except Exception as e:
        return f"Hotel details error: {str(e)}"

def search_hotels_by_coordinates(
    latitude: float,
    longitude: float,
    checkin_date: str = None,
    checkout_date: str = None,
    adults: int = 2,
    rooms: int = 1,
    currency: str = "USD"
) -> str:
    """
    Search for hotels by coordinates using RapidAPI
    
    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        checkin_date: Check-in date (YYYY-MM-DD)
        checkout_date: Check-out date (YYYY-MM-DD)
        adults: Number of adults
        rooms: Number of rooms
        currency: Currency code
        
    Returns:
        Formatted hotel search results
    """
    if not RAPIDAPI_KEY:
        return "Hotel search API not configured. Please set RAPIDAPI_KEY in your .env file"
    
    try:
        # Set default dates if not provided
        if not checkin_date:
            checkin_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        if not checkout_date:
            checkout_date = (datetime.now() + timedelta(days=9)).strftime("%Y-%m-%d")
        
        # RapidAPI Hotels.com search by coordinates
        url = "https://hotels-com-provider.p.rapidapi.com/v1/hotels/search"
        
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": RAPIDAPI_HOST
        }
        
        params = {
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "latitude": latitude,
            "longitude": longitude,
            "sort_order": "RELEVANCE"
        }
        
        # Make API request
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        
        # Format the response (similar to search_hotels function)
        if "results" in data and data["results"]:
            hotels = data["results"]
            
            if not hotels:
                return f"No hotels found near coordinates ({latitude}, {longitude}) from {checkin_date} to {checkout_date}"
            
            result = f"🏨 Hotels near coordinates ({latitude}, {longitude}) ({checkin_date} to {checkout_date}):\n\n"
            
            for i, hotel in enumerate(hotels[:5], 1):
                result += f"{i}. **{hotel.get('name', 'Unknown Hotel')}**\n"
                
                if 'rating' in hotel:
                    result += f"   - Rating: {hotel['rating']}/10\n"
                
                if 'price' in hotel and hotel['price']:
                    price_info = hotel['price']
                    if 'total' in price_info:
                        result += f"   - Price: {price_info['total']} {currency}\n"
                    elif 'amount' in price_info:
                        result += f"   - Price: {price_info['amount']} {currency}\n"
                
                if 'address' in hotel:
                    result += f"   - Address: {hotel['address']}\n"
                
                if 'id' in hotel:
                    result += f"   - Hotel ID: {hotel['id']}\n"
                
                result += "\n"
            
            return result.strip()
        else:
            return f"Hotel search completed for coordinates ({latitude}, {longitude}), but no detailed results available"
            
    except requests.exceptions.RequestException as e:
        return f"Failed to search hotels by coordinates: {str(e)}"
    except Exception as e:
        return f"Hotel search by coordinates error: {str(e)}"

# Create LangChain tools
hotel_search_tool = Tool(
    name="hotel_search",
    func=search_hotels,
    description="Search for hotels in a specific location with check-in/check-out dates. Input format: 'location, checkin_date, checkout_date, adults, rooms, currency' (dates in YYYY-MM-DD format)"
)

hotel_details_tool = Tool(
    name="hotel_details",
    func=get_hotel_details,
    description="Get detailed information about a specific hotel by ID. Input format: 'hotel_id'"
)

hotel_search_by_coordinates_tool = Tool(
    name="hotel_search_by_coordinates",
    func=search_hotels_by_coordinates,
    description="Search for hotels by coordinates. Input format: 'latitude, longitude, checkin_date, checkout_date, adults, rooms, currency' (dates in YYYY-MM-DD format)"
)


# List of available hotel tools
hotel_tools = [hotel_search_tool, hotel_details_tool, hotel_search_by_coordinates_tool]