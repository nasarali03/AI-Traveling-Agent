"""
FastAPI Travel Agent API - Entry Point

This is the main entry point for the Travel Agent API.
Run with: uvicorn main:app --reload
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router

# Lifespan event handler for startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for startup and shutdown events.
    This replaces the deprecated @app.on_event decorators.
    """
    # Startup
    print("🚀 Travel Agent API is starting up...")
    yield
    # Shutdown
    print("🛑 Travel Agent API is shutting down...")

# Create FastAPI application instance with lifespan
app = FastAPI(
    title="Travel Agent API",
    version="1.0.0",
    description="A production-ready FastAPI application for travel agent services",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173", "http://127.0.0.1:5173"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],   # Allow all headers
)

# Root endpoint - API status check
@app.get("/")
async def root():
    """
    Root endpoint that returns a welcome message.
    This endpoint confirms the API is running successfully.
    """
    return {"message": "Travel Agent API is running 🚀"}

# Include API routes with versioning
app.include_router(router, prefix="/api/v1")
