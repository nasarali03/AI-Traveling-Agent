# AI Travel Agent

A full-stack AI-powered travel agent application with intelligent weather integration, Firebase authentication, and comprehensive travel planning capabilities.

## 🌟 Key Features

- **🤖 Modular AI Architecture**: Intelligent recommendations using Gemini 2.0 Flash grounding and Groq Llama 3.3 70B generation
- **🌤️ Weather Integration**: Automatic weather data for destinations using OpenWeatherMap API
- **🏨 Hotel Search**: Find and book accommodations using RapidAPI hotel services
- **🔐 Firebase Authentication**: Secure user authentication with Google Sign-In and email/password
- **🎨 Modern UI**: Beautiful React frontend with Tailwind CSS
- **🛠️ Enhanced LangChain Tools**: Advanced tool orchestration with automatic weather and hotel data retrieval
- **📱 Responsive Design**: Works seamlessly on desktop and mobile
- **🎯 Accurate Destination Data**: Enhanced LLM chains for precise travel planning

## 🏗️ Project Structure

```
ai-traveling-agent/
├── backend/                    # FastAPI Backend
│   ├── main.py                # FastAPI application entry point
│   ├── requirements.txt       # Python dependencies
│   ├── api/                   # API routes
│   │   ├── __init__.py
│   │   ├── routes.py          # Main API endpoints
│   │   ├── auth_routes.py     # Authentication endpoints
│   │   ├── weather_routes.py  # Weather API endpoints
│   │   ├── weather_tools_routes.py # Weather tools for AI agent
│   │   └── hotel_tools_routes.py # Hotel tools for AI agent
│   └── core/                  # Core functionality
│       ├── __init__.py
│       ├── config.py          # Environment configuration
│       ├── auth.py            # Firebase authentication
│       ├── ai_services.py     # Main AI orchestrator
│       ├── grounding_service.py # Gemini 2.0 Flash grounding service
│       ├── generation_service.py # Groq Llama 3.3 70B generation service
│       ├── agent_service.py   # AI agent with tool orchestration
│       ├── weather_service.py # Weather data service
│       ├── weather_tool.py    # LangChain weather tools
│       └── hotel_tool.py      # LangChain hotel tools
├── frontend/                  # React Frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── auth/          # Authentication components
│   │   │   ├── Header.js      # App header
│   │   │   ├── Dashboard.js   # Main dashboard
│   │   │   ├── ChatInterface.js # Chat interface
│   │   │   └── MessageBubble.js # Message display
│   │   ├── services/          # API services
│   │   │   └── api.js         # Backend API calls
│   │   ├── firebase.js        # Firebase configuration
│   │   └── App.js             # Main React component
│   ├── package.json           # Node.js dependencies
│   └── tailwind.config.js     # Tailwind configuration
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- Firebase project (for authentication)
- API keys for AI services and weather

### Backend Setup

```bash
cd backend
pip install -r requirements.txt

# Create .env file with your API keys
echo "GEMINI_API_KEY=your_gemini_api_key" > .env
echo "GROQ_API_KEY=your_groq_api_key" >> .env
echo "WEATHER_API_KEY=your_openweathermap_api_key" >> .env
echo "FIREBASE_CREDENTIALS=firebase_key.json" >> .env

# Start the backend
uvicorn main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install

# Configure Firebase (see Firebase Setup section)
# Update src/firebase.js with your Firebase config

npm run dev
```

## 🤖 AI Features

### **Modular AI Architecture**

- **Grounding Service**: Gemini 2.0 Flash for intelligent query analysis and destination extraction
- **Generation Service**: Groq Llama 3.3 70B for comprehensive travel response generation
- **Agent Service**: Advanced tool orchestration with automatic weather and hotel data retrieval
- **Main Orchestrator**: Intelligent method selection (agent > grounding+generation > fallback)

### **Enhanced Capabilities**

- **Accurate Destination Data**: Enhanced LLM chains for precise travel planning
- **Context-Aware Processing**: Considers travel purpose, dates, budget, and preferences
- **Automatic Tool Usage**: Agent automatically retrieves real-time weather and hotel data
- **Structured Data Extraction**: Parses destinations, dates, travelers, budget, and travel preferences
- **Fallback System**: Graceful degradation with multiple processing methods
- **Real-time Processing**: Fast AI responses with live weather and hotel data

## 🛠️ Technology Stack

### Backend

- **FastAPI**: Modern Python web framework
- **LangChain**: AI model integration and tool orchestration
- **Modular AI Services**: Separate services for grounding, generation, and agent management
- **Pydantic**: Data validation
- **Python 3.8+**: Runtime environment

### Frontend

- **React 18**: Modern React with hooks
- **JavaScript**: Modern ES6+ JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Create React App**: React build tool
- **Lucide React**: Beautiful icons

## 📡 API Endpoints

### Main Endpoints

- `GET /` - API status
- `GET /api/v1/health` - Health check
- `POST /api/v1/query` - Process travel queries with AI agent and weather tools

### Authentication Endpoints

- `POST /api/v1/auth/login` - Email/password login
- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/google-login` - Google OAuth login
- `GET /api/v1/auth/verify-token` - Token verification

### Weather Endpoints

- `GET /api/v1/weather/current?city=London` - Current weather
- `GET /api/v1/weather/forecast?city=London&days=5` - Weather forecast
- `GET /api/v1/weather-tools/available` - Available weather tools
- `GET /api/v1/weather-tools/current/{location}` - Weather via LangChain tool

### Hotel Endpoints

- `GET /api/v1/hotel-tools/available` - Available hotel tools
- `POST /api/v1/hotel-tools/search` - Search hotels via LangChain tool
- `POST /api/v1/hotel-tools/details` - Get hotel details by ID
- `POST /api/v1/hotel-tools/search-by-coordinates` - Search hotels by coordinates
- `GET /api/v1/hotel-tools/search/{location}` - Simple hotel search

## 🔧 Environment Variables

### Backend (.env)

```env
# AI Services
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key

# Weather Service
WEATHER_API_KEY=your_openweathermap_api_key

# Hotel Search Service (RapidAPI)
RAPIDAPI_KEY=your_rapidapi_key
RAPIDAPI_HOST=hotels4.p.rapidapi.com

# Firebase Authentication
FIREBASE_CREDENTIALS=firebase_key.json

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True
```

### Frontend Configuration

Update `src/firebase.js` with your Firebase project configuration:

```javascript
const firebaseConfig = {
  apiKey: "your-api-key",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project-id",
  // ... other config
};
```

## 🚀 Deployment

### Backend

- Deploy to any Python hosting service
- Configure environment variables
- Set up API keys for AI services

### Frontend

- Build with `npm run build`
- Deploy to static hosting (Vercel, Netlify, etc.)
- Configure API URL for production

## 🌤️ Weather Integration

The AI agent automatically provides weather information when users ask about destinations:

### Example Queries:

- **"Plan a trip to London"** → Gets current weather + 5-day forecast + hotel options for London
- **"What's the weather in Tokyo?"** → Provides current weather conditions
- **"I'm visiting Paris in December"** → Shows weather forecast, packing suggestions, and hotel recommendations
- **"Find hotels in New York"** → Searches for accommodations with availability and pricing via RapidAPI

### Weather Data Includes:

- 🌡️ Current temperature and conditions
- 📅 5-day weather forecast
- 💨 Wind speed and direction
- 💧 Humidity and pressure
- ☁️ Cloud coverage and visibility
- 🌧️ Precipitation probability

## 🧠 AI Architecture

The application uses a sophisticated modular AI architecture designed for accurate destination data and comprehensive travel planning:

### **Processing Methods**

1. **AI Agent (Best)**:

   - Uses Groq Llama 3.3 70B with automatic tool usage
   - Retrieves real-time weather and hotel data
   - Most comprehensive and accurate responses
   - Requires: Groq API key + tool subscriptions

2. **Grounding + Generation (Fallback)**:

   - Gemini 2.0 Flash for query analysis and destination extraction
   - Groq Llama 3.3 70B for response generation
   - Good for general travel advice without real-time data
   - Requires: Gemini + Groq API keys

3. **Basic Fallback (Limited)**:
   - Basic query acknowledgment when AI services unavailable
   - Limited functionality for development/testing

### **Service Components**

- **Grounding Service**: Analyzes user queries and extracts structured travel information
- **Generation Service**: Creates comprehensive travel responses with destination insights
- **Agent Service**: Orchestrates tools for real-time weather and hotel data
- **Main Orchestrator**: Intelligently selects the best available processing method

### **Enhanced Features**

- **Accurate Destination Data**: Enhanced LLM chains for precise travel planning
- **Context-Aware Processing**: Considers travel purpose, dates, budget, and preferences
- **Automatic Tool Usage**: Agent automatically uses weather and hotel tools
- **Structured Data Extraction**: Parses destinations, dates, travelers, budget, and preferences
- **Service Monitoring**: Tracks availability of all AI services
- **Graceful Degradation**: Multiple fallback methods ensure reliability

## 🏨 Hotel Search Integration

The AI agent provides comprehensive hotel search capabilities using RapidAPI services:

### Hotel Search Features:

- **🔍 Multi-Provider Search**: Uses Booking.com, Expedia, and Hotels.com APIs via RapidAPI
- **📍 Location-Based Search**: Search hotels by city name or coordinates
- **📅 Date-Specific Results**: Filter by check-in and check-out dates
- **💰 Real-Time Pricing**: Get current hotel rates and availability
- **⭐ Ratings & Reviews**: Access hotel ratings and guest reviews
- **🏢 Detailed Information**: Hotel amenities, location, and contact details

### Example Hotel Queries:

- **"Find hotels in Paris"** → Returns available hotels with prices and ratings
- **"Search hotels near Times Square"** → Location-based hotel search
- **"Hotels in London from Dec 15-20"** → Date-specific hotel availability
- **"Budget hotels in Tokyo"** → Filtered search results

### RapidAPI Integration:

The system uses multiple RapidAPI hotel services for maximum reliability:

1. **Booking.com API** - Primary hotel search
2. **Expedia API** - Secondary search option
3. **Hotels.com API** - Tertiary fallback option

### API Configuration:

```env
# RapidAPI Configuration
RAPIDAPI_KEY=your_rapidapi_key
RAPIDAPI_HOST=hotels4.p.rapidapi.com
```

## 🔐 Firebase Authentication

### Features:

- **Email/Password Authentication**: Traditional login/signup
- **Google OAuth**: One-click Google Sign-In
- **Persistent Sessions**: Stay logged in across browser sessions
- **Secure Token Management**: JWT-based authentication

### Setup:

1. Create a Firebase project
2. Enable Authentication with Email/Password and Google
3. Download service account key
4. Update `src/firebase.js` with your config

## 📱 Features

- **🤖 AI-Powered Travel Planning**: Get personalized recommendations with weather data
- **🌤️ Automatic Weather Integration**: Weather info included in travel suggestions
- **🔐 Secure Authentication**: Firebase-based user management
- **💬 Interactive Chat Interface**: Real-time chat with AI agent
- **📱 Responsive Design**: Works on desktop and mobile
- **🎨 Modern UI**: Beautiful interface with Tailwind CSS
- **⚡ Real-time Processing**: Fast AI responses
- **🛠️ Extensible Tools**: Easy to add new AI tools and integrations

## 🔗 API Integration

The frontend communicates with the backend through REST API calls:

```javascript
// Example API call for travel query with weather
const response = await fetch("http://localhost:8000/api/v1/query", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ query: "Plan a trip to London" }),
});

const data = await response.json();
// Response includes AI recommendations + weather data
```

## 🛠️ Development

### Adding New Tools

The system is designed to be extensible with the modular architecture. To add new tools:

1. Create a new tool in `backend/core/` (e.g., `restaurant_tool.py`)
2. Follow the LangChain Tool pattern
3. Add to the appropriate service in `agent_service.py`
4. Update the agent prompt to include new tool descriptions
5. The modular architecture automatically handles tool integration

### Example Tool Structure:

```python
from langchain.tools import Tool

def fetch_hotels(location: str) -> str:
    # Your tool logic here
    return "Hotel information"

hotel_tool = Tool(
    name="hotel_search",
    func=fetch_hotels,
    description="Search for hotels in a specific location"
)
```

## 🔧 Troubleshooting

### Common Issues:

1. **Weather API not working**: Check `WEATHER_API_KEY` in `.env`
2. **Authentication failing**: Verify Firebase configuration
3. **AI services not working**: Check `GROQ_API_KEY` and `GEMINI_API_KEY`
4. **Hotel search not working**: Verify `RAPIDAPI_KEY` and RapidAPI subscription
5. **AI agent not using tools**: Ensure both Groq and tool APIs are configured
6. **Grounding service failing**: Check Gemini API key and quota
7. **Generation service failing**: Check Groq API key and model availability
8. **Tools not loading**: Ensure all dependencies are installed

### Debug Mode:

Enable debug logging by setting `DEBUG=True` in your `.env` file.

### RapidAPI Setup:

1. **Get RapidAPI Key**:

   - Visit [RapidAPI](https://rapidapi.com/)
   - Sign up for a free account
   - Get your API key from the dashboard

2. **Subscribe to Hotel APIs**:

   - Search for "Booking.com" on RapidAPI
   - Subscribe to the free tier (if available)
   - Repeat for Expedia and Hotels.com APIs

3. **Configure Environment**:

   ```env
   RAPIDAPI_KEY=your_rapidapi_key_here
   ```

4. **Test Hotel Search**:
   - Restart your backend server
   - Try searching for hotels in the frontend
   - Check backend logs for any API errors

## 📚 Documentation

- [Backend API Documentation](./backend/README.md)
- [Frontend Component Documentation](./frontend/README.md)
- [Firebase Setup Guide](./frontend/FIREBASE_SETUP_INSTRUCTIONS.md)
- [AI Architecture Documentation](./backend/AI_ARCHITECTURE.md)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly (both backend and frontend)
5. Submit a pull request

### Development Guidelines:

- Follow the existing code structure
- Add proper error handling
- Include API documentation for new endpoints
- Test with both authenticated and unauthenticated users

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain** for AI tool integration
- **OpenWeatherMap** for weather data
- **Firebase** for authentication
- **FastAPI** for the robust backend
- **React** for the modern frontend
