import random
from python_simulation.config import *

class EnergyGenerator:

    @staticmethod
    def get_voltage():
        return round(
            random.uniform(
                VOLTAGE_MIN,
                VOLTAGE_MAX
            ),
            2
        )

    @staticmethod
    def get_current():
        return round(
            random.uniform(
                CURRENT_MIN,
                CURRENT_MAX
            ),
            2
        )