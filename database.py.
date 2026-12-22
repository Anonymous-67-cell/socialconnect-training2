
import sqlite3
import os
from datetime import datetime, timezone

DATABASE = os.environ.get(
    "DATABASE_PATH",
    "training.db"
)


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def record_event(event_type):
    allowed_events = {
        "training_started",
        "quiz_answered",
        "training_completed"
    }

    if event_type not in allowed_events:
        raise ValueError("Invalid event type")

    with get_connection() as db:
        db.execute(
            """
            INSERT INTO events (event_type, created_at)
            VALUES (?, ?)
            """,
            (
                event_type,
                datetime.now(timezone.utc).isoformat()
            )
        )


def get_statistics():
    with get_connection() as db:
        rows = db.execute("""
            SELECT event_type, COUNT(*) AS total
            FROM events
            GROUP BY event_type
        """).fetchall()

    return {
        row["event_type"]: row["total"]
        for row in rows
    }
