class StateManager:

    def __init__(self):
        self.previous_state = {}

        self.metric_directions = {
            "temperature": "lower",
            "battery": "higher"
        }

    def analyze(self, current_state):

        if not self.previous_state:
            self.previous_state = current_state.copy()

            return {
                "status": "INITIAL_STATE",
                "changes": []
            }

        changes = []

        for key, current_value in current_state.items():

            if key not in self.previous_state:
                changes.append({
                    "field": key,
                    "old_value": None,
                    "new_value": current_value,
                    "change": "ADDED",
                    "trend": "UNKNOWN"
                })
                continue

            old_value = self.previous_state[key]
            delta = current_value - old_value

            if delta == 0:
                change = "UNCHANGED"
                trend = "STABLE"

            else:
                change = "CHANGED"
                direction = self.metric_directions.get(key)

                if direction == "lower":
                    trend = "IMPROVED" if delta < 0 else "WORSENED"

                elif direction == "higher":
                    trend = "IMPROVED" if delta > 0 else "WORSENED"

                else:
                    trend = "UNKNOWN"

            changes.append({
                "field": key,
                "old_value": old_value,
                "new_value": current_value,
                "delta": delta,
                "change": change,
                "trend": trend
            })

        trends = [item["trend"] for item in changes]

        if not trends:
            status = "STABLE"
        elif "IMPROVED" in trends and "WORSENED" in trends:
            status = "MIXED"
        elif "WORSENED" in trends:
            status = "DETERIORATING"
        elif "IMPROVED" in trends:
            status = "IMPROVING"
        elif "UNKNOWN" in trends:
            status = "CHANGED"
        else:
            status = "STABLE"

        self.previous_state = current_state.copy()

        return {
            "status": status,
            "changes": changes
        }

    def get_previous_state(self):
        return self.previous_state.copy()