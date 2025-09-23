# AI Travel Agent

A full-stack AI-powered travel agent application with FastAPI backend and React frontend.

## 🏗️ Project Structure

```
ai-traveling-agent/
├── backend/                 # FastAPI Backend
│   ├── main.py             # FastAPI application entry point
│   ├── requirements.txt    # Python dependencies
│   ├── api/               # API routes
│   │   ├── __init__.py
│   │   └── routes.py      # API endpoints
│   └── core/              # Core functionality
│       ├── __init__.py
│       ├── config.py      # Environment configuration
│       ├── auth.py        # Firebase authentication
│       └── ai_services.py # LangChain AI services
├── frontend/              # React Frontend
│   ├── src/
│   │   ├── App.tsx        # Main React component
│   │   ├── main.tsx       # Application entry point
│   │   └── index.css      # Global styles
│   ├── package.json       # Node.js dependencies
│   └── tailwind.config.js # Tailwind configuration
└── README.md              # This file
```

## 🚀 Quick Start

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## 🤖 AI Features

- **Gemini 2.0 Flash**: Query grounding and analysis
- **Groq Llama 3.3 70B**: Response generation
- **LangChain Integration**: Pure LangChain implementation
- **Real-time Processing**: Fast AI responses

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

- `GET /` - API status
- `GET /api/v1/health` - Health check
- `POST /api/v1/query` - Process travel queries

## 🔧 Environment Variables

### Backend (.env)

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
FIREBASE_CREDENTIALS=firebase_key.json
```

### Frontend (.env)

```env
VITE_API_URL=http://localhost:8000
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

## 📱 Features

- **AI-Powered Travel Planning**: Get personalized recommendations
- **Real-time Processing**: Fast response times
- **Modern UI**: Beautiful, responsive design
- **Type Safety**: Full TypeScript support
- **Error Handling**: Graceful error management

## 🔗 API Integration

The frontend communicates with the backend through REST API calls:

```typescript
// Example API call
const response = await fetch("http://localhost:8000/api/v1/query", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ query: "Travel query here" }),
});
```

## 📚 Documentation

- [Backend Documentation](./backend/README.md)
- [Frontend Documentation](./frontend/README.md)
- [API Documentation](./backend/README.md#api-endpoints)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.
