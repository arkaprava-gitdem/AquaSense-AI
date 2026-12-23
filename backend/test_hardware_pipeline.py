
import sys
from pathlib import Path

# Add backend folder to Python import path
BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR))

from serial_reader import parse_sensor_line
from hardware_database import (
    initialize_hardware_database,
    save_hardware_reading,
    get_hardware_readings
)

print("===================================")
print(" AQUASENSE AI - PIPELINE TEST")
print("===================================")

initialize_hardware_database()

print("\n1. Database initialized successfully!")

test_message = """
{
    "device_id": "ESP32_TEST_01",
    "temperature_c": 27.5,
    "ph": 7.2,
    "dissolved_oxygen_mg_l": 6.8
}
"""

print("\n2. Processing JSON message...")

data = parse_sensor_line(test_message)

if data is not None:

    print("3. JSON parsing successful!")

    save_hardware_reading(data, data_source="TEST")

    print("4. Database storage successful!")

    readings = get_hardware_readings()

    print("\n5. Retrieved database records:")

    for reading in readings:
        print(reading)

    print("\nPIPELINE TEST COMPLETED!")

else:
    print("Pipeline failed: Invalid JSON data.")
