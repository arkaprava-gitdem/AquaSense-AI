
from datetime import datetime, timezone, timedelta

from sensor_monitor import check_sensor_health

now = datetime.now(timezone.utc)

# Artificial test records, not real sensor data
test_readings = [
    {
        "data_source": "HARDWARE",
        "timestamp": now.isoformat(),
        "measurements": {
            "temperature_c": 27.5,
            "ph": 7.2
        }
    },
    {
        "data_source": "HARDWARE",
        "timestamp": (
            now - timedelta(minutes=5)
        ).isoformat(),
        "measurements": {
            "dissolved_oxygen_mg_l": 6.8
        }
    }
]

results = check_sensor_health(
    test_readings,
    timeout_seconds=60
)

print("\nAQUASENSE AI - SENSOR HEALTH TEST")
print("--------------------------------")

for sensor, details in results.items():

    print(
        sensor,
        "|",
        details["status"],
        "| Last seen:",
        details["last_seen"]
    )
