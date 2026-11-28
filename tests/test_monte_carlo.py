import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sim.monte_carlo_runner import run_monte_carlo


class TestMonteCarloRobustness(unittest.TestCase):
    def test_stage2_monte_carlo_high_reliability(self):
        summary = run_monte_carlo(
            mode=2,
            num_trials=4,
            max_current_m_s=0.18,
            thrust_variation_pct=10.0,
            fault_probability=0.5,
            seed=2026,
            dt=0.02,
        )
        self.assertEqual(summary["num_trials"], 4)
        self.assertGreaterEqual(summary["success_rate_pct"], 75.0)
        self.assertLess(summary["worst_cross_track_error_m"], 3.0)


if __name__ == "__main__":
    unittest.main()
