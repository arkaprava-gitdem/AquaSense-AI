
from serial_reader import parse_sensor_line

from hardware_validator import validate_hardware_data

from hardware_database import (
    initialize_hardware_database,
    save_hardware_reading,
    get_hardware_readings
)


initialize_hardware_database()

test_messages = [

    # Valid test message
    '{"device_id":"ESP32_TEST_02","temperature_c":27.5}',

    # Invalid pH
    '{"device_id":"ESP32_TEST_02","ph":18}',

    # Invalid text
    '{"device_id":"ESP32_TEST_02","temperature_c":"hello"}'

]

for message in test_messages:

    print("\n-----------------------------")
    print("Incoming:", message)

    data = parse_sensor_line(message)

    if data is None:
        print("Rejected by JSON parser!")
        continue

    result = validate_hardware_data(data)

    if result["valid"]:

        save_hardware_reading(
            data,
            data_source="TEST"
        )

        print("VALIDATED AND SAVED!")

    else:

        print("REJECTED BY VALIDATOR!")

        for error in result["errors"]:
            print(error)


print("\n-----------------------------")
print("FINAL DATABASE RECORDS")

for reading in get_hardware_readings():
    print(reading)

print("\nVALIDATED PIPELINE TEST COMPLETED!")
