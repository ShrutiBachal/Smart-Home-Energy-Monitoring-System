from python_simulation.config import *

class CostCalculator:

    @staticmethod
    def calculate_cost(
        energy
    ):
        return round(
            energy * TARIFF_RATE,
            2
        )