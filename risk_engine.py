import math


class RiskEngine:

    def __init__(self):
        self.thresholds = {
            "critical_ttc": 1.0,
            "high_ttc": 2.0,
            "medium_ttc": 4.0,
            "low_ttc": 6.0
        }

    def evaluate(self, data):

        if not isinstance(data, dict):
            raise TypeError("Input must be a dictionary")

        required = (
            "vehicle_speed",
            "obstacle_speed",
            "distance"
        )

        for field in required:
            if field not in data:
                raise ValueError(f"Missing field: {field}")

            value = data[field]

            if isinstance(value, bool):
                raise ValueError(f"{field} must be numeric")

            if not isinstance(value, (int, float)):
                raise ValueError(f"{field} must be numeric")

            if not math.isfinite(value):
                raise ValueError(f"{field} must be finite")

            if value < 0:
                raise ValueError(f"{field} cannot be negative")

        vehicle_speed = data["vehicle_speed"]
        obstacle_speed = data["obstacle_speed"]
        distance = data["distance"]

        closing_speed = vehicle_speed - obstacle_speed

        if distance == 0:
            ttc = 0.0
            level = "CRITICAL_RISK"
            reason = "Zero distance detected."

        elif closing_speed <= 0:
            ttc = None
            level = "NORMAL"
            reason = "No positive closing speed detected."

        else:
            ttc = distance / closing_speed

            if ttc <= self.thresholds["critical_ttc"]:
                level = "CRITICAL_RISK"
            elif ttc <= self.thresholds["high_ttc"]:
                level = "HIGH_RISK"
            elif ttc <= self.thresholds["medium_ttc"]:
                level = "MEDIUM_RISK"
            elif ttc <= self.thresholds["low_ttc"]:
                level = "LOW_RISK"
            else:
                level = "NORMAL"

            reason = "Object is approaching the vehicle."

        return {
            "risk_level": level,
            "closing_speed": closing_speed,
            "ttc": ttc,
            "distance": distance,
            "reason": reason
        }
