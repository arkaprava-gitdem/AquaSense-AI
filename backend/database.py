
import sqlite3
import pandas as pd
from pathlib import Path

# Locate the AquaSense project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file location
DB_PATH = BASE_DIR / "data" / "aquasense.db"


# --------------------------------
# 1. INITIALIZE DATABASE
# --------------------------------

def initialize_database():

    # Ensure data folder exists
    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            device_id TEXT,

            temperature_c REAL,

            ph REAL,

            dissolved_oxygen_mg_l REAL,

            timestamp TEXT,

            data_source TEXT

        )
    """)

    connection.commit()
    connection.close()

    print("AquaSense database initialized!")


# --------------------------------
# 2. SAVE SENSOR READING
# --------------------------------

def save_reading(data):

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        INSERT INTO readings (

            device_id,
            temperature_c,
            ph,
            dissolved_oxygen_mg_l,
            timestamp,
            data_source

        )

        VALUES (?, ?, ?, ?, ?, ?)
    """, (

        "DEMO_DEVICE_01",

        data.get("Temperature"),

        data.get("pH"),

        data.get("Dissolved Oxygen"),

        str(data.get("Time")),

        "SIMULATED"

    ))

    connection.commit()
    connection.close()


# --------------------------------
# 3. RETRIEVE SENSOR HISTORY
# --------------------------------

def get_readings():

    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT

            id,

            temperature_c AS Temperature,

            ph AS pH,

            dissolved_oxygen_mg_l AS "Dissolved Oxygen",

            timestamp AS Time,

            data_source AS Source

        FROM readings

        ORDER BY id DESC

        LIMIT 100
    """

    df = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return df.sort_values("id")
