"""
SAAVI Health Check
Release 0.3
"""

from app.config.settings import DATA_DIR, LOG_DIR


class HealthCheck:

    def run(self):

        report = {
            "logs_directory": LOG_DIR.exists(),
            "data_directory": DATA_DIR.exists(),
        }

        report["healthy"] = all(report.values())

        return report