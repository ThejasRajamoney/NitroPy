import time
from fastapi import FastAPI, Depends
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
import sys

from app.config import settings
from app.routers import auth, users, items
from app.middleware.logging import LoggingMiddleware
from app.database import engine, Base

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown logic (if any) could go here

# Configure Loguru
logger.remove()
logger.add(sys.stdout, format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}", level="INFO")

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="A production-ready REST API service built with FastAPI",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom Logging Middleware
app.add_middleware(LoggingMiddleware)

# Routes
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["Auth"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["Users"])
app.include_router(items.router, prefix=f"{settings.API_V1_STR}/items", tags=["Items"])

@app.get("/", include_in_schema=False)
async def root():
    """
    Redirect to interactive documentation.
    """
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    """
    Public health check endpoint.
    """
    return {"status": "ok", "timestamp": time.time()}

@app.get("/metrics")
async def get_metrics():
    """
    Basic metrics endpoint.
    """
    return {
        "project": settings.PROJECT_NAME,
        "version": "1.0.0",
        "debug": settings.DEBUG,
        "uptime": time.process_time()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
