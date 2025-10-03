"""
Main FastAPI Application
Azure Tenant Audit & Cleanup Tool
"""
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from pathlib import Path

from app.config import get_settings
from app.routes import inventory, advisor, defender, cleanup
from app.services.azure_auth import get_auth_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Azure Tenant Audit & Cleanup Tool - Inventory, recommendations, and resource management",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_path = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

# Templates
templates_path = Path(__file__).parent / "templates"
templates = Jinja2Templates(directory=str(templates_path))

# Include routers
app.include_router(inventory.router)
app.include_router(advisor.router)
app.include_router(defender.router)
app.include_router(cleanup.router)


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """
    Serve the main dashboard page
    """
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint
    
    Returns:
        Health status
    """
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "version": settings.app_version
    }


@app.get("/api/auth/test")
async def test_authentication():
    """
    Test Azure authentication
    
    Returns:
        Authentication test result
    """
    try:
        auth_service = get_auth_service()
        success, message = auth_service.test_authentication()
        
        return {
            "success": success,
            "message": message
        }
    except Exception as e:
        logger.error(f"Authentication test failed: {str(e)}")
        return {
            "success": False,
            "message": str(e)
        }


@app.on_event("startup")
async def startup_event():
    """
    Application startup event
    """
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info(f"Debug mode: {settings.debug}")
    
    # Test Azure authentication on startup
    try:
        auth_service = get_auth_service()
        success, message = auth_service.test_authentication()
        if success:
            logger.info(f"Azure authentication successful: {message}")
        else:
            logger.warning(f"Azure authentication failed: {message}")
    except Exception as e:
        logger.error(f"Error during startup authentication test: {str(e)}")


@app.on_event("shutdown")
async def shutdown_event():
    """
    Application shutdown event
    """
    logger.info(f"Shutting down {settings.app_name}")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
