"""
AI for Mental Health Support - FastAPI Backend
Main application entry point
"""

import sys
from pathlib import Path

# Add backend directory to Python path (handles import of ml_logic from any working directory)
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir))

from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import logging
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================
# Startup & Shutdown Events
# ============================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app lifecycle (startup & shutdown)"""
    # Startup: Initialize ML engines
    logger.info("🚀 Starting AI for Mental Health Support API...")
    try:
        from app.routes.analyze import init_engines
        init_engines()
        logger.info("✅ ML engines initialized successfully")
    except Exception as e:
        logger.error(f"❌ Failed to initialize ML engines: {e}")
        raise
    
    yield  # App runs here
    
    # Shutdown
    logger.info("🛑 Shutting down API...")
    logger.info("Cleanup complete")


# ============================================
# FastAPI App Initialization
# ============================================

app = FastAPI(
    title="AI for Mental Health Support API",
    description="Comprehensive API for emotional analysis, vocal fatigue detection, sedentary burnout correlation, and mental health support. Features Gemini 1.5 Flash LLM integration and audio biomarker analysis.",
    version="2.0.0",
    lifespan=lifespan
)

# CORS Middleware Configuration
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:5174",
    "http://localhost:5175",
    os.getenv("FRONTEND_URL", "http://localhost:5175"),
    os.getenv("FRONTEND_URL_PROD", "https://yourapp.com")
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================
# Routes
# ============================================

# Health Check Endpoint
@app.get("/health", tags=["Health"])
def health_check():
    """
    Health check endpoint to verify API is running
    """
    return {
        "status": "healthy",
        "version": "2.0.0",
        "service": "AI for Mental Health Support API",
        "features": [
            "Emotion Analysis (Gemini 1.5 Flash)",
            "Vocal Fatigue Biomarker Detection",
            "Sedentary Behavior Analysis",
            "Burnout Risk Assessment",
            "Professional Escalation Routing"
        ]
    }

# Root endpoint
@app.get("/", tags=["Info"])
def root():
    """API information and documentation links"""
    return {
        "name": "AI for Mental Health Support API",
        "version": "2.0.0",
        "description": "Comprehensive mental health analysis with novel sedentary burnout detection",
        "documentation": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "analyze": "POST /api/analyze - Core analysis endpoint",
            "health": "GET /health - Health check",
            "root": "GET / - This endpoint"
        }
    }

# Import and include routes
from app.routes import analyze

app.include_router(analyze.router)

# ============================================
# Error Handlers
# ============================================

@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """Handle validation errors"""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "Validation Error",
            "detail": str(exc)
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle unexpected errors"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Internal Server Error",
            "detail": "An unexpected error occurred. Please try again later."
        }
    )

# ============================================
# Main Execution
# ============================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
