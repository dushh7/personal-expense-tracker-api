from fastapi import FastAPI
from fastapi import Request
import time

from app.database import Base, engine
from app.utils.logger import logger
from app.utils.exceptions import (
    global_exception_handler
)

import app.models

from app.routers.expense import (
    router as expense_router
)

# Create tables
Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title="Personal Expense Tracker API",
    description="""
    Production-style Expense Tracker API.

    Features:

    * CRUD Operations
    * Analytics
    * Database Integration
    * Logging
    """,
    version="1.0.0"
)

# Global exception handler
app.add_exception_handler(
    Exception,
    global_exception_handler
)

# Register routers
app.include_router(
    expense_router
)

# Startup Event
@app.on_event("startup")
async def startup():
    logger.info(
        "Expense Tracker API Started"
    )

# Request Logging Middleware
@app.middleware("http")
async def log_requests(
    request: Request,
    call_next
):
    start = time.time()

    response = await call_next(
        request
    )

    duration = round(
        time.time() - start,
        3
    )

    logger.info(
        f"{request.method} "
        f"{request.url.path} "
        f"{response.status_code} "
        f"{duration}s"
    )

    return response

@app.get(
    "/",
    tags=["Root"]
)
def home():
    logger.info(
        "Home endpoint accessed"
    )

    return {
        "message": "Welcome to Personal Expense Tracker API",
        "status": "running"
    }

@app.get(
    "/health",
    tags=["Health"]
)
def health():
    logger.info(
        "Health check executed"
    )

    return {
        "server_status": "healthy",
        "application": "expense_tracker"
    }