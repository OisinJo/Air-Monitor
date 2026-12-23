import sqlite3

DB_NAME = "air_monitor.db"


def get_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY,
            co2_ppm INTEGER NOT NULL,
            temperature_c REAL NOT NULL,
            humidity_pct REAL NOT NULL,
            recorded_at TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()

def save_reading(reading):
    connection = get_connection()
    connection.execute(
        """
        INSERT INTO readings (co2_ppm, temperature_c, humidity_pct, recorded_at)
        VALUES (?, ?, ?, ?)
        """,
        (
            reading["co2_ppm"],
            reading["temperature_c"],
            reading["humidity_pct"],
            reading["recorded_at"],
        ),
    )
    connection.commit()
    connection.close()

def get_recent_readings(limit):
    connection = get_connection()
    rows = connection.execute(
        "SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()
    connection.close()
    return [dict(row) for row in reversed(rows)]

def get_latest_reading():
    connection = get_connection()
    row = connection.execute(
        "SELECT * FROM readings ORDER BY id DESC LIMIT 1"
    ).fetchone()
    connection.close()
    if row is None:
        return None
    return dict(row)