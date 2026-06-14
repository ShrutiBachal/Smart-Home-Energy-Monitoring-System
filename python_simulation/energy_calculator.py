class EnergyCalculator:

    def __init__(self):
        self.total_energy = 0

    def calculate_power(
        self,
        voltage,
        current
    ):
        return round(
            voltage * current,
            2
        )

    def calculate_energy(
        self,
        power,
        interval
    ):
        return (
            power * interval
        ) / (1000 * 3600)

    def update_energy(
        self,
        power,
        interval
    ):
        energy = self.calculate_energy(
            power,
            interval
        )

        self.total_energy += energy

        return self.total_energy