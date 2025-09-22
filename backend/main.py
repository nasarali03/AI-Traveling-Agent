"""
FastAPI Travel Agent API - Entry Point

This is the main entry point for the Travel Agent API.
Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router

# Create FastAPI application instance
app = FastAPI(
    title="Travel Agent API",
    version="1.0.0",
    description="A production-ready FastAPI application for travel agent services"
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

# Optional: Add startup and shutdown events for future extensions
@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    print("🚀 Travel Agent API is starting up...")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup services on shutdown"""
    print("🛑 Travel Agent API is shutting down...")
