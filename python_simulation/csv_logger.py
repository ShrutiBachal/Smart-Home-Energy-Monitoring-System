import pandas as pd
import os

from python_simulation.config import *

class CSVLogger:
    @staticmethod
    def initialize():

        os.makedirs(
            os.path.dirname(CSV_FILE),
            exist_ok=True
        )

        if not os.path.exists(CSV_FILE):

            pd.DataFrame(columns=[
                "Timestamp",
                "Voltage",
                "Current",
                "Power",
                "Energy",
                "Cost",
                "AlertStatus"
            ]).to_csv(
                CSV_FILE,
                index=False
            )

    @staticmethod
    def save(
        timestamp,
        voltage,
        current,
        power,
        energy,
        cost,
        alert
    ):

        row = pd.DataFrame([{
            "Timestamp": timestamp,
            "Voltage": voltage,
            "Current": current,
            "Power": power,
            "Energy": energy,
            "Cost": cost,
            "AlertStatus": alert
        }])

        row.to_csv(
            CSV_FILE,
            mode="a",
            header=False,
            index=False
        )