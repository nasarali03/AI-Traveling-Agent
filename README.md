# AI Travel Agent

A full-stack AI-powered travel agent application with intelligent weather integration, Firebase authentication, and comprehensive travel planning capabilities.

## 🌟 Key Features

- **🤖 AI-Powered Travel Planning**: Intelligent recommendations using Gemini 2.0 Flash and Groq Llama 3.3 70B
- **🌤️ Weather Integration**: Automatic weather data for destinations using OpenWeatherMap API
- **🏨 Hotel Search**: Find and book accommodations using RapidAPI hotel services
- **🔐 Firebase Authentication**: Secure user authentication with Google Sign-In and email/password
- **🎨 Modern UI**: Beautiful React frontend with Tailwind CSS
- **🛠️ LangChain Tools**: Extensible tool system for weather, hotels, and future integrations
- **📱 Responsive Design**: Works seamlessly on desktop and mobile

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
│       ├── ai_services.py     # LangChain AI services with tools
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

- **Gemini 2.0 Flash**: Query grounding and analysis
- **Groq Llama 3.3 70B**: Response generation with tool calling
- **LangChain Tools**: Weather integration and extensible tool system
- **AI Agent**: Intelligent agent that automatically uses weather tools
- **Fallback System**: Graceful degradation if tools fail
- **Real-time Processing**: Fast AI responses with weather data

## 🛠️ Technology Stack

### Backend

- **FastAPI**: Modern Python web framework
- **LangChain**: AI model integration
- **Pydantic**: Data validation
- **Python 3.8+**: Runtime environment

### Frontend

- **React 18**: Modern React with hooks
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Vite**: Fast build tool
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

The system is designed to be extensible. To add new tools:

1. Create a new tool in `backend/core/` (e.g., `hotel_tool.py`)
2. Follow the LangChain Tool pattern
3. Add to `weather_tools` list in `ai_services.py`
4. Update the agent prompt to include new tool descriptions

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
3. **AI agent not responding**: Check `GROQ_API_KEY` and `GEMINI_API_KEY`
4. **Hotel search not working**: Verify `RAPIDAPI_KEY` and RapidAPI subscription
5. **Tools not loading**: Ensure all dependencies are installed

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
