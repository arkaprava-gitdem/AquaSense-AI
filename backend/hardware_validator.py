
import math

# Basic measurement limits.
# Confirm these against the exact sensor datasheets
# before using actual hardware readings.

SENSOR_LIMITS = {
    "temperature_c": (-55, 125),
    "ph": (0, 14),
    "dissolved_oxygen_mg_l": (0, 20),
    "ammonia_mg_l": (0, 100),
    "tds_ppm": (0, 1000),
    "orp_mv": (-2000, 2000),
    "water_level_cm": (25, 800),
    "flow_l_min": (0, 30)
}

SENSOR_FIELDS = [
    "temperature_c",
    "ph",
    "dissolved_oxygen_mg_l",
    "turbidity",
    "ammonia_mg_l",
    "tds_ppm",
    "orp_mv",
    "water_level_cm",
    "flow_l_min"
]


def validate_hardware_data(data):

    errors = []
    valid_measurements = {}

    # Check input format
    if not isinstance(data, dict):
        return {
            "valid": False,
            "errors": ["Input must be a dictionary"],
            "measurements": {}
        }

    # Check device ID
    device_id = data.get("device_id")

    if not isinstance(device_id, str) or not device_id.strip():
        errors.append("Missing or invalid device ID")

    # Check sensor measurements
    for field in SENSOR_FIELDS:

        if field not in data or data[field] is None:
            continue

        value = data[field]

        # Reject Boolean and non-numeric values
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"{field}: Value must be numeric")
            continue

        if not math.isfinite(value):
            errors.append(f"{field}: Value must be finite")
            continue

        # Apply known measurement limits
        if field in SENSOR_LIMITS:

            minimum, maximum = SENSOR_LIMITS[field]

            if not minimum <= value <= maximum:
                errors.append(
                    f"{field}: Value outside configured range "
                    f"({minimum} to {maximum})"
                )
                continue

        valid_measurements[field] = value

    if not valid_measurements:
        errors.append("No valid sensor measurements found")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "measurements": valid_measurements
    }
