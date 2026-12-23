
from hardware_database import (
    initialize_hardware_database,
    save_hardware_reading,
    get_hardware_readings
)

# Initialize hardware database
initialize_hardware_database()

# Sample test message (NOT real sensor data)
sample_data = {
    "device_id": "ESP32_TEST_01",
    "temperature_c": 27.5,
    "ph": 7.2,
    "dissolved_oxygen_mg_l": 6.8
}

# Save test reading
save_hardware_reading(sample_data, data_source="TEST")

print("Test data saved successfully!")

# Retrieve saved readings
readings = get_hardware_readings()

print("\nDATABASE RECORDS:")

for reading in readings:
    print(reading)
