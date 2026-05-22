import sqlite3
from datetime import datetime
import os

DB_NAME = "water_tracker.db"

print("DB Path:", os.path.abspath(DB_NAME))


def create_tables():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS water_intake (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                intake_ml INTEGER,
                date TEXT
            )
        """)

        conn.commit()


def log_intake(user_id, intake_ml):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        date_today = datetime.today().strftime('%Y-%m-%d')

        cursor.execute("""
            INSERT INTO water_intake (user_id, intake_ml, date)
            VALUES (?, ?, ?)
        """, (user_id, intake_ml, date_today))

        conn.commit()


def get_intake_history(user_id):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT intake_ml, date
            FROM water_intake
            WHERE user_id = ?
            ORDER BY date DESC
        """, (user_id,))

        return cursor.fetchall()


create_tables()

# log_intake("user_123", 750)

print(get_intake_history("user_123"))
