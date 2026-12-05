import math


class InputProcessor:

    def process(self, raw_data):

        if not isinstance(raw_data, dict):
            raise TypeError("Input must be a dictionary")

        processed_data = {}
        errors = []

        for field in ("temperature", "battery"):

            if field not in raw_data:
                continue

            value = raw_data[field]

            if isinstance(value, bool) or not isinstance(value, (int, float)):
                errors.append(f"{field}: must be numeric")
                continue

            if not math.isfinite(value):
                errors.append(f"{field}: must be finite")
                continue

            if field == "battery" and not 0 <= value <= 100:
                errors.append("battery: must be between 0 and 100")
                continue

            processed_data[field] = value

        if errors:
            raise ValueError("; ".join(errors))

        if not processed_data:
            raise ValueError("No valid input received")

        return processed_data