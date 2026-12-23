import unittest
import copy
from decimal import Decimal
from drift_planner import analyze

class TestAudit(unittest.TestCase):
    def test_gap(self):
        a=analyze({"current_values":{"A":60,"B":40},"target_weights":{"A":".5","B":".5"}})
        self.assertEqual(a["rows"][0]["notional_gap_to_target"],-10)
        self.assertEqual(a["gross_notional_gap"],20);self.assertEqual(a["net_notional_gap"],0)
    def test_target_only(self):
        a=analyze({"current_values":{"A":100},"target_weights":{"B":"1"}})
        self.assertEqual(a["rows"][1]["current_weight"],0)
    def test_invalid_weights(self):
        with self.assertRaises(ValueError):analyze({"current_values":{"A":100},"target_weights":{"A":".9"}})
    def test_short(self):
        with self.assertRaises(ValueError):analyze({"current_values":{"A":100,"B":-20},"target_weights":{"A":"1"}})
    def test_zero_value(self):
        with self.assertRaises(ValueError):analyze({"current_values":{"A":0},"target_weights":{"A":"1"}})
    def test_strict_boundary(self):
        a=analyze({"current_values":{"A":55,"B":45},"target_weights":{"A":".5","B":".5"},"drift_threshold":".05"})
        self.assertFalse(any(r["outside_threshold"] for r in a["rows"]))
    def test_bad_threshold(self):
        with self.assertRaises(ValueError):analyze({"current_values":{"A":1},"target_weights":{"A":"1"},"drift_threshold":-1})

if __name__ == "__main__":
    unittest.main()
