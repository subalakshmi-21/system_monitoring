"""System information and metrics endpoints.

Routes here stay thin: they just call into app.services.metrics and
return the result. This keeps the HTTP layer easy to test and easy to
swap/extend without touching the underlying data-gathering logic.
"""

import logging

from fastapi import APIRouter

from app.services import metrics

logger = logging.getLogger("system-monitor")

router = APIRouter(prefix="/system", tags=["system"])


@router.get("/info")
def system_info() -> dict:
    """Return basic system information (OS, hostname, CPU count, etc.)."""
    logger.info("System info endpoint called")
    return metrics.get_system_info()


@router.get("/metrics")
def system_metrics() -> dict:
    """Return current CPU, memory and disk usage percentages."""
    logger.info("System metrics endpoint called")
    return metrics.get_system_metrics()
