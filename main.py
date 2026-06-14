from datetime import datetime
import time

from python_simulation.energy_generator import EnergyGenerator
from python_simulation.energy_calculator import EnergyCalculator
from python_simulation.cost_calculator import CostCalculator

INTERVAL = 5

def main():
    calculator = EnergyCalculator()

    print(
        "\nSmart Energy Monitor Started\n"
    )

    for _ in range(20):

        voltage = EnergyGenerator.get_voltage()

        current = EnergyGenerator.get_current()

        power = calculator.calculate_power(
            voltage,
            current
        )

        energy = calculator.update_energy(
            power,
            INTERVAL
        )

        cost = CostCalculator.calculate_cost(
            energy
        )


        timestamp = datetime.now()

        print(
            f"{timestamp} | "
            f"{voltage}V | "
            f"{current}A | "
            f"{power}W | "
            f"{energy:.4f}kWh | "
            f"₹{cost} | "
        )

        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()