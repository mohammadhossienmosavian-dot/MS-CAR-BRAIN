class SafetyManager:

    def __init__(self):
        self.thresholds = {
            "temperature_warning": 40,
            "temperature_critical": 60,
            "battery_warning": 20,
            "battery_critical": 5
        }

    def evaluate(self, state):

        level = "NORMAL"
        reasons = []

        temperature = state.get("temperature")
        battery = state.get("battery")

        if temperature is not None:

            if temperature >= self.thresholds["temperature_critical"]:
                level = "CRITICAL"
                reasons.append("Critical temperature detected.")

            elif temperature > self.thresholds["temperature_warning"]:
                level = "WARNING"
                reasons.append("High temperature detected.")

        if battery is not None:

            if battery <= self.thresholds["battery_critical"]:
                level = "CRITICAL"
                reasons.append("Critical battery level detected.")

            elif battery < self.thresholds["battery_warning"]:
                if level != "CRITICAL":
                    level = "WARNING"

                reasons.append("Low battery level detected.")

        return {
            "level": level,
            "operation_allowed": level != "CRITICAL",
            "reasons": reasons
        }

    def get_thresholds(self):
        return self.thresholds.copy()