"""
SAAVI Configuration Manager
Release 0.2
"""

from pathlib import Path
from dotenv import dotenv_values


class ConfigManager:
    """Loads and provides application configuration."""

    def __init__(self):
        self._config = {}

    def load(self):
        project_root = Path(__file__).resolve().parents[2]

        env_file = project_root / ".env"

        if env_file.exists():
            self._config = dict(dotenv_values(env_file))
        else:
            example = project_root / ".env.example"
            if example.exists():
                self._config = dict(dotenv_values(example))
            else:
                self._config = {}

    def get(self, key, default=None):
        return self._config.get(key, default)