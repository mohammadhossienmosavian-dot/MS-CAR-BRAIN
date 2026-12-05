import unittest
from unittest.mock import patch

from main import BrainCore


class TestBrainCoreSafety(unittest.TestCase):

    def setUp(self):
        self.brain = BrainCore()

    def test_normal_state_allows_decisions(self):

        result = self.brain.receive_input({
            "temperature": 25,
            "battery": 90
        })

        self.assertIsInstance(result, list)
        self.assertEqual(result[0]["action"], "NO_ACTION")

    def test_warning_state_allows_decisions(self):

        result = self.brain.receive_input({
            "temperature": 45,
            "battery": 10
        })

        actions = [item["action"] for item in result]

        self.assertIn("HIGH_TEMPERATURE_WARNING", actions)
        self.assertIn("LOW_BATTERY_WARNING", actions)

    def test_critical_temperature_blocks_engine(self):

        with patch.object(
            self.brain.decision_engine,
            "evaluate_all",
            side_effect=AssertionError(
                "Decision Engine must not run during critical state."
            )
        ):

            result = self.brain.receive_input({
                "temperature": 65,
                "battery": 80
            })

        self.assertEqual(result[0]["action"], "BLOCK_OPERATION")

    def test_critical_battery_blocks_engine(self):

        with patch.object(
            self.brain.decision_engine,
            "evaluate_all",
            side_effect=AssertionError(
                "Decision Engine must not run during critical state."
            )
        ):

            result = self.brain.receive_input({
                "temperature": 25,
                "battery": 5
            })

        self.assertEqual(result[0]["action"], "BLOCK_OPERATION")

    def test_invalid_input_never_reaches_decision_engine(self):

        with patch.object(
            self.brain.decision_engine,
            "evaluate_all",
            side_effect=AssertionError(
                "Invalid input must not reach Decision Engine."
            )
        ):

            result = self.brain.receive_input({
                "temperature": "hello",
                "battery": 150
            })

        self.assertEqual(result, "INVALID_INPUT")

    def test_boolean_input_is_rejected(self):

        result = self.brain.receive_input({
            "temperature": True,
            "battery": 90
        })

        self.assertEqual(result, "INVALID_INPUT")


if __name__ == "__main__":

    unittest.main(verbosity=2)