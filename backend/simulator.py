
import pandas as pd
import random
from datetime import datetime, timedelta


def generate_sensor_data():

    readings = []

    # Generate 30 demonstration readings
    for i in range(30):

        timestamp = datetime.now() - timedelta(
            minutes=(29 - i) * 2
        )

        temperature = round(
            random.uniform(26.0, 29.0), 2
        )

        ph = round(
            random.uniform(6.8, 7.6), 2
        )

        dissolved_oxygen = round(
            random.uniform(5.5, 7.5), 2
        )

        readings.append({

            "Time": timestamp,

            "Temperature": temperature,

            "pH": ph,

            "Dissolved Oxygen": dissolved_oxygen

        })

    # Convert readings into a Pandas DataFrame
    df = pd.DataFrame(readings)

    return df
