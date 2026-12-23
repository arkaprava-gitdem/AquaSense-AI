
from datetime import datetime, timezone


def generate_sensor_alerts(sensor_health):

    alerts = []

    current_time = datetime.now(
        timezone.utc
    ).isoformat()

    for sensor_name, details in sensor_health.items():

        status = details["status"]

        if status == "NOT SEEN":

            alerts.append({
                "sensor": sensor_name,
                "severity": "WARNING",
                "message": (
                    f"{sensor_name} has not "
                    "reported any readings."
                ),
                "timestamp": current_time
            })

        elif status == "STALE":

            alerts.append({
                "sensor": sensor_name,
                "severity": "WARNING",
                "message": (
                    f"{sensor_name} readings "
                    "have become outdated."
                ),
                "timestamp": current_time
            })

    return alerts
