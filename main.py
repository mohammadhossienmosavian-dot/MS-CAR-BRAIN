from decision_engine import DecisionEngine
from memory_system import MemorySystem
from input_processor import InputProcessor
from decision_logger import DecisionLogger
from state_manager import StateManager
from safety_manager import SafetyManager


class BrainCore:

    def __init__(self):

        self.name = "M.S BRAIN CORE"
        self.version = "0.8.1"
        self.status = "INITIALIZED"

        self.current_state = {}

        self.memory = MemorySystem()
        self.decision_engine = DecisionEngine()
        self.input_processor = InputProcessor()
        self.logger = DecisionLogger()
        self.state_manager = StateManager()
        self.safety_manager = SafetyManager()

        self.setup_rules()

    def setup_rules(self):

        self.decision_engine.add_rule(
            lambda state: state.get("temperature", 0) > 40,
            "HIGH_TEMPERATURE_WARNING",
            priority=100,
            reason="Temperature exceeded the warning threshold."
        )

        self.decision_engine.add_rule(
            lambda state: state.get("battery", 100) < 20,
            "LOW_BATTERY_WARNING",
            priority=80,
            reason="Battery level is below the warning threshold."
        )

    def start(self):

        print("=" * 45)
        print(self.name)
        print("Version:", self.version)
        print("Status:", self.status)
        print("=" * 45)

        print("Brain Core is online.")
        print("Rules loaded:", self.decision_engine.get_rules_count())
        print("Safety Manager: ACTIVE")

    def receive_input(self, raw_data):

        try:

            data = self.input_processor.process(raw_data)
            self.current_state = data

            print("\nValidated Input:", data)

            state_result = self.state_manager.analyze(data)

            print("\n--- STATE ANALYSIS ---")
            print("Overall Status:", state_result["status"])

            for item in state_result["changes"]:

                print(
                    item["field"],
                    ":",
                    item["old_value"],
                    "->",
                    item["new_value"],
                    "| Trend:",
                    item["trend"]
                )

            safety_result = self.safety_manager.evaluate(data)

            print("\n--- SAFETY MANAGER ---")
            print("Safety Level:", safety_result["level"])
            print("Operation Allowed:", safety_result["operation_allowed"])

            for reason in safety_result["reasons"]:
                print("Safety Warning:", reason)

            self.logger.log_safety_event(
                data,
                safety_result["level"],
                safety_result["reasons"],
                safety_result["operation_allowed"]
            )

            # FINAL SAFETY GATE
            if safety_result["level"] == "CRITICAL" or not safety_result["operation_allowed"]:

                decisions = [{
                    "action": "BLOCK_OPERATION",
                    "priority": 1000,
                    "reason": "Critical safety condition detected."
                }]

            else:

                decisions = self.decision_engine.evaluate_all(data)

                if not decisions:

                    decisions = [{
                        "action": "NO_ACTION",
                        "priority": 0,
                        "reason": "No active rule matched the current state."
                    }]

            actions = [item["action"] for item in decisions]

            print("\n--- DECISION RESULTS ---")

            for item in decisions:

                print("Action:", item["action"])
                print("Priority:", item["priority"])
                print("Reason:", item["reason"])
                print("-" * 30)

            self.memory.remember("last_input", data)
            self.memory.remember("last_decision", actions)
            self.memory.remember("last_state_analysis", state_result)
            self.memory.remember("last_safety_status", safety_result)

            self.logger.log_decision(
                data,
                actions,
                [item["reason"] for item in decisions],
                safety_result=safety_result
            )

            print("Decision count:", len(decisions))
            print("Decision logged successfully.")

            return decisions

        except (TypeError, ValueError) as error:

            print("INPUT ERROR:", error)

            self.logger.log_safety_event(
                raw_data,
                "INVALID_INPUT",
                [str(error)],
                False
            )

            return "INVALID_INPUT"

    def show_memory(self):

        print("\nStored Memory:")
        print(self.memory.get_all_memory())

    def show_decision_history(self):

        self.logger.show_history()


if __name__ == "__main__":

    brain = BrainCore()
    brain.start()

    print("\n--- TEST 1: NORMAL STATE ---")
    brain.receive_input({
        "temperature": 25,
        "battery": 90
    })

    print("\n--- TEST 2: WARNING STATE ---")
    brain.receive_input({
        "temperature": 45,
        "battery": 10
    })

    print("\n--- TEST 3: CRITICAL TEMPERATURE ---")
    brain.receive_input({
        "temperature": 65,
        "battery": 80
    })

    print("\n--- TEST 4: CRITICAL BATTERY ---")
    brain.receive_input({
        "temperature": 25,
        "battery": 5
    })

    print("\n--- TEST 5: INVALID TEMPERATURE AND BATTERY ---")
    brain.receive_input({
        "temperature": "hello",
        "battery": 150
    })

    print("\n--- TEST 6: BOOLEAN INPUT ---")
    brain.receive_input({
        "temperature": True,
        "battery": 90
    })

    print("\n--- TEST 7: INFINITE INPUT ---")
    brain.receive_input({
        "temperature": float("inf"),
        "battery": 90
    })

    brain.show_memory()
    brain.show_decision_history()