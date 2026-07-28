"""
SAAVI Logger
Release 0.2
"""

import logging
from pathlib import Path


def initialize_logger():

    project_root = Path(__file__).resolve().parents[2]

    log_dir = project_root / "logs"
    log_dir.mkdir(exist_ok=True)

    logfile = log_dir / "saavi.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(logfile, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    logging.info("Logger initialized.")

    return logging.getLogger("SAAVI")