class DecisionEngine:

    def __init__(self):
        self.rules = []

    def add_rule(self, condition, action, priority=0, reason=""):
        rule = {
            "condition": condition,
            "action": action,
            "priority": priority,
            "reason": reason
        }

        self.rules.append(rule)
        self.rules.sort(
            key=lambda item: item["priority"],
            reverse=True
        )

    def evaluate_all(self, state):
        decisions = []

        for rule in self.rules:
            if rule["condition"](state):
                decisions.append({
                    "action": rule["action"],
                    "priority": rule["priority"],
                    "reason": rule["reason"]
                })

        return decisions

    def evaluate(self, state):
        decisions = self.evaluate_all(state)

        if decisions:
            return decisions[0]["action"]

        return "NO_ACTION"

    def get_rules_count(self):
        return len(self.rules)