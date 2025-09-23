"""
Configuration management for Travel Agent API

This module handles environment variable loading and configuration settings.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Firebase configuration
FIREBASE_CREDENTIALS = os.getenv("FIREBASE_CREDENTIALS", "firebase_config.json")

# API configuration
API_TITLE = os.getenv("API_TITLE", "Travel Agent API")
API_VERSION = os.getenv("API_VERSION", "1.0.0")

# Server configuration
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Database configuration (for future use)
DATABASE_URL = os.getenv("DATABASE_URL", "")

# External API keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

# RapidAPI configuration
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST", "hotels4.p.rapidapi.com")


# Booking.com API credentials (keeping for backward compatibility)
BOOKING_AFFILIATE_ID = os.getenv("BOOKING_AFFILIATE_ID", "")
BOOKING_API_TOKEN = os.getenv("BOOKING_API_TOKEN", "")
BOOKING_API_URL = os.getenv("BOOKING_API_URL", "https://demandapi-sandbox.booking.com/3.1")

# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
