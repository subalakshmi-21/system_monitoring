"""FastAPI application entry point.

This module creates the FastAPI app instance and defines the two
simplest endpoints: a welcome message and a health check.
More specific endpoints (system info, metrics) will be added via
routers in app/routes/ in a later step.
"""

import logging

from fastapi import FastAPI

from app import config
from app.routes import system

config.configure_logging()
logger = logging.getLogger("system-monitor")

app = FastAPI(
    title="System Health Monitoring API",
    description="A simple API exposing system health and resource metrics.",
    version=config.APP_VERSION,
)

app.include_router(system.router)


@app.get("/")
def read_root() -> dict:
    """Return a welcome message confirming the API is reachable."""
    logger.info("Root endpoint called")
    return {"message": "Welcome to the System Health Monitoring API"}


@app.get("/health")
def health_check() -> dict:
    """Return the application's health status."""
    logger.info("Health check endpoint called")
    return {
        "status": "healthy",
        "application": config.APP_NAME,
        "version": config.APP_VERSION,
    }
