import sqlite3
from datetime import datetime
from pathlib import Path

DB_FILE = Path(__file__).parent.parent / "requests.db"


def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS math_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation TEXT NOT NULL,
                input TEXT NOT NULL,
                result TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)
        conn.commit()


def log_request(operation: str, input_data: str, result: str):
    timestamp = datetime.utcnow().isoformat()
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO math_requests (operation, input, result, timestamp)
            VALUES (?, ?, ?, ?)
        """, (operation, input_data, result, timestamp))
        conn.commit()


def get_all_requests():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM math_requests ORDER BY timestamp DESC")
        return cursor.fetchall()
