
import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "aquasense.db"


def initialize_hardware_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS hardware_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            data_source TEXT NOT NULL,
            payload_json TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_hardware_reading(data, data_source="HARDWARE"):

    connection = sqlite3.connect(DB_PATH)

    timestamp = data.get("timestamp")

    if not timestamp:
        timestamp = datetime.now(timezone.utc).isoformat()

    connection.execute("""
        INSERT INTO hardware_readings (
            device_id,
            timestamp,
            data_source,
            payload_json
        )
        VALUES (?, ?, ?, ?)
    """, (
        data["device_id"],
        timestamp,
        data_source,
        json.dumps(data)
    ))

    connection.commit()
    connection.close()


def get_hardware_readings():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.execute("""
        SELECT id, device_id, timestamp,
               data_source, payload_json
        FROM hardware_readings
        ORDER BY id DESC
        LIMIT 100
    """)

    rows = cursor.fetchall()
    connection.close()

    readings = []

    for row in rows:
        readings.append({
            "id": row[0],
            "device_id": row[1],
            "timestamp": row[2],
            "data_source": row[3],
            "measurements": json.loads(row[4])
        })

    return readings
