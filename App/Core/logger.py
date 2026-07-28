"""
SAAVI Logger
Release 0.3
"""

import logging
from logging.handlers import RotatingFileHandler

from app.config.settings import LOG_DIR, LOG_FILE, DEFAULT_LOG_LEVEL


def initialize_logger():

    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger("SAAVI")

    if logger.handlers:
        return logger

    level = getattr(logging, DEFAULT_LOG_LEVEL.upper(), logging.INFO)

    logger.setLevel(level)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8"
    )

    console_handler = logging.StreamHandler()

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("Logger initialized.")

    return logger