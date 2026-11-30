"""Application configuration, loaded from environment variables.

Keeping configuration here (instead of hardcoded in main.py) means the
same code can run differently in different environments just by
changing environment variables - no code edits needed. This is exactly
how Docker (`-e` / env_file) and Kubernetes (ConfigMaps/Secrets) will
configure this app later.

For local development, python-dotenv loads variables from a `.env`
file (if present) into the process environment before we read them.
`.env` is git-ignored; `.env.example` documents the expected keys.
"""

import logging
import os

from dotenv import load_dotenv

load_dotenv()

APP_NAME: str = os.getenv("APP_NAME", "system-monitor")
APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO").upper()
HOST: str = os.getenv("HOST", "127.0.0.1")
PORT: int = int(os.getenv("PORT", "8000"))


def configure_logging() -> None:
    """Configure root logging once, using the LOG_LEVEL env variable."""
    level = getattr(logging, LOG_LEVEL, logging.INFO)
    logging.basicConfig(level=level)
