"""
SAAVI Bootstrap
Release 0.3
"""

from app.config.config_manager import ConfigManager
from app.core.health import HealthCheck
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

        database = DatabaseManager()

        self.database = database.initialize()

        health = HealthCheck().run()

        self.logger.info("Configuration loaded.")
        self.logger.info(f"Database : {self.database}")
        self.logger.info(f"Health Status : {health}")

        self.logger.info("Bootstrap completed.")