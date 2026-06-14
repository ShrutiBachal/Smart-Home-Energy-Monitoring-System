from datetime import datetime
import time

from python_simulation.energy_generator import EnergyGenerator
from python_simulation.energy_calculator import EnergyCalculator
from python_simulation.cost_calculator import CostCalculator
from python_simulation.alert_engine import AlertEngine
from python_simulation.csv_logger import CSVLogger
from python_simulation.report_generator import ReportGenerator
from python_simulation.chart_generator import ChartGenerator

INTERVAL = 5

def main():
    CSVLogger.initialize()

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

        alert = AlertEngine.check_alert(
            power
        )


        timestamp = datetime.now()

        print(
            f"{timestamp} | "
            f"{voltage}V | "
            f"{current}A | "
            f"{power}W | "
            f"{energy:.4f}kWh | "
            f"₹{cost} | "
            f"{alert}"
        )

        CSVLogger.save(
            timestamp,
            voltage,
            current,
            power,
            energy,
            cost,
            alert
        )

        time.sleep(INTERVAL)

        ReportGenerator.generate()

        ChartGenerator.generate()

if __name__ == "__main__":
    main()