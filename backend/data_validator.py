
import math


# --------------------------------
# 1. CHECK NUMERIC VALUES
# --------------------------------

def is_valid_number(value):

    if value is None:
        return False

    if isinstance(value, bool):
        return False

    if not isinstance(value, (int, float)):
        return False

    if not math.isfinite(value):
        return False

    return True


# --------------------------------
# 2. VALIDATE INDIVIDUAL SENSORS
# --------------------------------

def validate_sensor_data(data):

    results = {}

    # Temperature validation
    temperature = data.get("Temperature")

    if is_valid_number(temperature):

        results["Temperature"] = {
            "status": "VALID",
            "value": temperature
        }

    else:

        results["Temperature"] = {
            "status": "INVALID",
            "value": temperature
        }

    # pH validation
    ph = data.get("pH")

    if is_valid_number(ph) and 0 <= ph <= 14:

        results["pH"] = {
            "status": "VALID",
            "value": ph
        }

    else:

        results["pH"] = {
            "status": "INVALID",
            "value": ph
        }

    # Dissolved oxygen validation
    oxygen = data.get("Dissolved Oxygen")

    if is_valid_number(oxygen) and oxygen >= 0:

        results["Dissolved Oxygen"] = {
            "status": "VALID",
            "value": oxygen
        }

    else:

        results["Dissolved Oxygen"] = {
            "status": "INVALID",
            "value": oxygen
        }

    return results


# --------------------------------
# 3. CHECK OVERALL SENSOR STATUS
# --------------------------------

def get_system_status(results):

    for sensor in results.values():

        if sensor["status"] == "INVALID":
            return "CHECK SENSOR DATA"

    return "ALL READINGS VALID"
