from python_simulation.config import *

class AlertEngine:

    @staticmethod
    def check_alert(power):

        if power > POWER_THRESHOLD:
            return "ALERT"

        return "NORMAL"