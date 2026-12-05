import unittest

from risk_engine import RiskEngine


class TestRiskEngine(unittest.TestCase):

    def setUp(self):
        self.engine = RiskEngine()

    def test_normal_risk(self):
        result = self.engine.evaluate({
            "vehicle_speed": 10,
            "obstacle_speed": 0,
            "distance": 100
        })
        self.assertEqual(result["risk_level"], "NORMAL")

    def test_critical_risk(self):
        result = self.engine.evaluate({
            "vehicle_speed": 20,
            "obstacle_speed": 0,
            "distance": 10
        })
        self.assertEqual(result["risk_level"], "CRITICAL_RISK")

    def test_high_risk(self):
        result = self.engine.evaluate({
            "vehicle_speed": 20,
            "obstacle_speed": 0,
            "distance": 30
        })
        self.assertEqual(result["risk_level"], "HIGH_RISK")

    def test_medium_risk(self):
        result = self.engine.evaluate({
            "vehicle_speed": 20,
            "obstacle_speed": 0,
            "distance": 60
        })
        self.assertEqual(result["risk_level"], "MEDIUM_RISK")

    def test_low_risk(self):
        result = self.engine.evaluate({
            "vehicle_speed": 20,
            "obstacle_speed": 0,
            "distance": 100
        })
        self.assertEqual(result["risk_level"], "LOW_RISK")

    def test_receding_obstacle(self):
        result = self.engine.evaluate({
            "vehicle_speed": 10,
            "obstacle_speed": 15,
            "distance": 5
        })
        self.assertIsNone(result["ttc"])
        self.assertEqual(result["risk_level"], "NORMAL")

    def test_invalid_negative_distance(self):
        with self.assertRaises(ValueError):
            self.engine.evaluate({
                "vehicle_speed": 10,
                "obstacle_speed": 0,
                "distance": -5
            })

    def test_boolean_rejected(self):
        with self.assertRaises(ValueError):
            self.engine.evaluate({
                "vehicle_speed": True,
                "obstacle_speed": 0,
                "distance": 10
            })

    def test_zero_distance_is_critical(self):
        result = self.engine.evaluate({
            "vehicle_speed": 0,
            "obstacle_speed": 0,
            "distance": 0
        })

        self.assertEqual(result["risk_level"], "CRITICAL_RISK")
        self.assertEqual(result["ttc"], 0.0)
        self.assertEqual(result["distance"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
