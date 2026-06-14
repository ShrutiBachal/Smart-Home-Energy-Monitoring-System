from datetime import datetime
import time

from python_simulation.energy_generator import EnergyGenerator

INTERVAL = 5

def main():

    print(
        "\nSmart Energy Monitor Started\n"
    )

    for _ in range(20):

        voltage = EnergyGenerator.get_voltage()

        current = EnergyGenerator.get_current()


        timestamp = datetime.now()

        print(
            f"{timestamp} | "
            f"{voltage}V | "
            f"{current}A | "
        )

        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()