"""System metrics and information gathering.

This module isolates all psutil/platform calls so the route handlers in
app/routes/system.py stay thin and easy to test (they just call these
functions and return the result).
"""

import os
import platform

import psutil


def get_system_info() -> dict:
    """Return basic, non-sensitive information about the host system."""
    return {
        "system": platform.system(),
        "node_name": platform.node(),
        "release": platform.release(),
        "machine": platform.machine(),
        "python_version": platform.python_version(),
        "cpu_count": psutil.cpu_count(logical=True),
    }


def get_system_metrics() -> dict:
    """Return current CPU, memory and disk usage percentages."""
    cpu_usage_percent = psutil.cpu_percent(interval=0.5)
    memory_usage_percent = psutil.virtual_memory().percent
    # os.sep gives "C:\\" on Windows and "/" on Linux/macOS, so this works
    # unchanged once the app runs inside a Linux-based Docker container.
    disk_usage_percent = psutil.disk_usage(os.path.abspath(os.sep)).percent

    return {
        "cpu_usage_percent": cpu_usage_percent,
        "memory_usage_percent": memory_usage_percent,
        "disk_usage_percent": disk_usage_percent,
    }
