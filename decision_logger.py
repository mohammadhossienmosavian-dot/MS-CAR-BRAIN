import json
import os
from datetime import datetime


class DecisionLogger:

    def __init__(self):
        self.log_file = "decision_history.json"
        self.history = []
        self.load_history()

    def load_history(self):

        if os.path.exists(self.log_file):

            try:
                with open(self.log_file, "r", encoding="utf-8") as file:
                    self.history = json.load(file)

                if not isinstance(self.history, list):
                    self.history = []

            except (json.JSONDecodeError, OSError):
                self.history = []

    def log_decision(self, input_data, decision, reason, safety_result=None):

        record = {
            "timestamp": datetime.now().astimezone().isoformat(),
            "event_type": "DECISION",
            "input": input_data,
            "decision": decision,
            "reason": reason,
            "safety": safety_result
        }

        self.history.append(record)
        self.save_history()

        return record

    def log_safety_event(self, raw_input, level, reasons, operation_allowed):

        record = {
            "timestamp": datetime.now().astimezone().isoformat(),
            "event_type": "SAFETY_EVENT",
            "input": repr(raw_input),
            "safety_level": level,
            "operation_allowed": operation_allowed,
            "reasons": reasons
        }

        self.history.append(record)
        self.save_history()

        return record

    def save_history(self):

        with open(self.log_file, "w", encoding="utf-8") as file:

            json.dump(
                self.history,
                file,
                ensure_ascii=False,
                indent=4
            )

    def get_history(self):
        return self.history

    def show_history(self):

        print("\n--- DECISION HISTORY ---")

        for record in self.history:
            print(record)