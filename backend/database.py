import sqlite3
from collections.abc import Generator
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().with_name("munchies.db")


def initialize_database() -> None:
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS dashboard_messages (
                id INTEGER PRIMARY KEY,
                message VARCHAR(200) NOT NULL
            )
            """
        )
        connection.execute(
            """
            INSERT INTO dashboard_messages (message)
            SELECT ?
            WHERE NOT EXISTS (SELECT 1 FROM dashboard_messages)
            """,
            ("Hello from SQLite",),
        )
        connection.commit()
    finally:
        connection.close()


def get_db() -> Generator[sqlite3.Connection, None, None]:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()
