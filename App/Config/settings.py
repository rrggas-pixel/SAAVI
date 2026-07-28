"""
Application Settings
Release 0.3
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
LOG_DIR = PROJECT_ROOT / "logs"
BACKUP_DIR = PROJECT_ROOT / "backups"

DATABASE_FILE = DATA_DIR / "saavi.db"
LOG_FILE = LOG_DIR / "saavi.log"

DEFAULT_LOG_LEVEL = "INFO"