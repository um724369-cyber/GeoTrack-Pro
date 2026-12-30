
import sqlite3
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "geotrack.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                city TEXT,
                country TEXT,
                source TEXT,
                timestamp TEXT
            )
        """)


def save_location(latitude, longitude, city,
                  country, source):

    if not -90 <= latitude <= 90:
        raise ValueError("Invalid latitude")

    if not -180 <= longitude <= 180:
        raise ValueError("Invalid longitude")

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO locations
            (latitude, longitude, city,
             country, source, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            latitude,
            longitude,
            city,
            country,
            source,
            datetime.now().isoformat(
                timespec="seconds"
            )
        ))


def get_locations():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM locations
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
    print(f"Database path: {DB_PATH}")
