import os
import pandas as pd
import matplotlib.pyplot as plt

from python_simulation.config import *

class ChartGenerator:

    @staticmethod
    def generate():

        os.makedirs(
            CHART_FOLDER,
            exist_ok=True
        )

        df = pd.read_csv(
            CSV_FILE
        )

        plt.figure()

        plt.plot(
            df["Power"]
        )

        plt.title(
            "Power Consumption"
        )

        plt.xlabel(
            "Reading"
        )

        plt.ylabel(
            "Watts"
        )

        plt.savefig(
            f"{CHART_FOLDER}/power_chart.png"
        )

        plt.close()

        plt.figure()

        plt.plot(
            df["Energy"]
        )

        plt.title(
            "Energy Consumption"
        )

        plt.xlabel(
            "Reading"
        )

        plt.ylabel(
            "kWh"
        )

        plt.savefig(
            f"{CHART_FOLDER}/energy_chart.png"
        )

        plt.close()

        print(
            "Charts Generated"
        )