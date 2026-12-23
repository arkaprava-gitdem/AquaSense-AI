
from alert_engine import generate_sensor_alerts


test_sensor_health = {

    "Temperature": {
        "status": "RECENT",
        "last_seen": "2026-12-23T10:00:00+00:00"
    },

    "pH": {
        "status": "NOT SEEN",
        "last_seen": "No reading received"
    },

    "Dissolved Oxygen": {
        "status": "STALE",
        "last_seen": "2026-12-23T09:00:00+00:00"
    }

}


alerts = generate_sensor_alerts(
    test_sensor_health
)


print("\nAQUASENSE AI ALERT ENGINE")
print("-------------------------")

if not alerts:

    print("No alerts generated.")

else:

    for alert in alerts:

        print("\nSensor:", alert["sensor"])
        print("Severity:", alert["severity"])
        print("Message:", alert["message"])
        print("Timestamp:", alert["timestamp"])
