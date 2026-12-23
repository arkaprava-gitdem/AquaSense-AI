
import serial
import json
import math


def parse_sensor_line(line):

    try:
        data = json.loads(line)

        if not isinstance(data, dict):
            raise ValueError("Data must be a JSON object")

        device_id = data.get("device_id")

        if not isinstance(device_id, str) or not device_id.strip():
            raise ValueError("Missing or invalid device ID")

        sensor_fields = [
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

        available_fields = [
            field for field in sensor_fields
            if field in data and data[field] is not None
        ]

        if not available_fields:
            raise ValueError("No sensor measurements received")

        for field in available_fields:

            value = data[field]

            if isinstance(value, bool):
                raise ValueError(f"Invalid value for {field}")

            if not isinstance(value, (int, float)):
                raise ValueError(f"Non-numeric value for {field}")

            if not math.isfinite(value):
                raise ValueError(f"Non-finite value for {field}")

        return data

    except json.JSONDecodeError:
        print("Invalid JSON message")
        return None

    except ValueError as error:
        print("Data error:", error)
        return None


def read_serial_data(port, baud_rate=9600):

    print("Connecting to:", port)

    with serial.Serial(port, baud_rate, timeout=2) as connection:

        print("Serial connection established!")

        while True:

            line = connection.readline().decode(
                "utf-8", errors="replace"
            ).strip()

            if not line:
                continue

            data = parse_sensor_line(line)

            if data is not None:

                print("Received sensor data:")
                print(data)

                yield data
