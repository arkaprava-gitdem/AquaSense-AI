
from datetime import datetime, timezone, timedelta

SENSORS = {
    "temperature_c": "Temperature",
    "ph": "pH",
    "dissolved_oxygen_mg_l": "Dissolved Oxygen",
    "turbidity": "Turbidity",
    "ammonia_mg_l": "Ammonia",
    "tds_ppm": "TDS",
    "orp_mv": "ORP",
    "water_level_cm": "Water Level",
    "flow_l_min": "Water Flow"
}


def check_sensor_health(readings, timeout_seconds=60):

    now = datetime.now(timezone.utc)

    sensor_last_seen = {
        field: None for field in SENSORS
    }

    # Examine only actual hardware records
    for reading in readings:

        if reading.get("data_source") != "HARDWARE":
            continue

        try:
            timestamp = datetime.fromisoformat(
                reading["timestamp"].replace("Z", "+00:00")
            )

            if timestamp.tzinfo is None:
                timestamp = timestamp.replace(
                    tzinfo=timezone.utc
                )

        except (ValueError, TypeError, AttributeError):
            continue

        measurements = reading.get("measurements", {})

        for field in SENSORS:

            value = measurements.get(field)

            if value is not None:

                previous = sensor_last_seen[field]

                if previous is None or timestamp > previous:
                    sensor_last_seen[field] = timestamp

    results = {}

    for field, name in SENSORS.items():

        last_seen = sensor_last_seen[field]

        if last_seen is None:

            status = "NOT SEEN"

        elif now - last_seen <= timedelta(
            seconds=timeout_seconds
        ):

            status = "RECENT"

        else:

            status = "STALE"

        results[name] = {
            "status": status,
            "last_seen": (
                last_seen.isoformat()
                if last_seen else "No reading received"
            )
        }

    return results
