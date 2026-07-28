"""
SAAVI Bootstrap
Release 0.2
"""

from app.config.config_manager import ConfigManager
from app.core.logger import initialize_logger
from app.storage.database_manager import DatabaseManager


class Bootstrap:

    def __init__(self):

        self.config = ConfigManager()
        self.logger = None
        self.database = None

    def start(self):

        self.config.load()

        self.logger = initialize_logger()

        db = DatabaseManager()

        self.database = db.initialize()

        self.logger.info("Configuration loaded.")

        self.logger.info(f"Database : {self.database}")

        self.logger.info("Bootstrap completed.")