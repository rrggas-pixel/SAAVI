"""
SAAVI Database Manager
Release 0.2
"""

import sqlite3
from pathlib import Path


class DatabaseManager:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        database_folder = project_root / "data"

        database_folder.mkdir(exist_ok=True)

        self.database = database_folder / "saavi.db"

    def initialize(self):

        connection = sqlite3.connect(self.database)

        connection.close()

        return self.database
        