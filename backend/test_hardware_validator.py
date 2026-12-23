
from hardware_validator import validate_hardware_data

# TEST 1: Valid sensor readings
test_1 = {
    "device_id": "ESP32_TEST_01",
    "temperature_c": 27.5,
    "ph": 7.2,
    "dissolved_oxygen_mg_l": 6.8
}

# TEST 2: Invalid pH
test_2 = {
    "device_id": "ESP32_TEST_01",
    "ph": 18
}

# TEST 3: Missing measurements
test_3 = {
    "device_id": "ESP32_TEST_01"
}

# TEST 4: Text instead of a number
test_4 = {
    "device_id": "ESP32_TEST_01",
    "temperature_c": "hello"
}

# TEST 5: Partial sensor availability
test_5 = {
    "device_id": "ESP32_TEST_01",
    "temperature_c": 28.0
}


tests = [
    ("VALID DATA", test_1),
    ("INVALID PH", test_2),
    ("MISSING DATA", test_3),
    ("NON-NUMERIC DATA", test_4),
    ("PARTIAL SENSOR DATA", test_5)
]

for test_name, test_data in tests:

    print("\n==============================")
    print(test_name)

    result = validate_hardware_data(test_data)

    print("Valid:", result["valid"])
    print("Measurements:", result["measurements"])
    print("Errors:", result["errors"])
