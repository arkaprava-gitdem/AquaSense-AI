
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR))

from serial_reader import read_serial_data
from hardware_database import (
    initialize_hardware_database,
    save_hardware_reading
)
from hardware_validator import validate_hardware_data


def start_receiver():

    initialize_hardware_database()

    COM_PORT = "COM3"  # Placeholder: confirm actual ESP32 port
    BAUD_RATE = 9600

    print("AquaSense AI Hardware Receiver Started")
    print("--------------------------------------")

    try:

        for data in read_serial_data(COM_PORT, BAUD_RATE):

            print("\nIncoming data:", data)

            result = validate_hardware_data(data)

            if result["valid"]:

                print("Validation successful!")

                save_hardware_reading(
                    data,
                    data_source="HARDWARE"
                )

                print("Reading saved successfully!")

            else:

                print("INVALID SENSOR DATA")

                for error in result["errors"]:
                    print("-", error)

                print("Reading rejected!")

    except Exception as error:

        print("Receiver error:", error)


if __name__ == "__main__":
    start_receiver()
