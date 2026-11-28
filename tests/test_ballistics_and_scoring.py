import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analysis.ballistics.water_exit_and_rocket_trajectory import (
    WaterExitAnalyzer,
    ModelRocketBallistics,
    MOTOR_PRESETS,
)
from analysis.scoring.competition_score_calculator import (
    Teknofest2026ScoreCalculator,
    VehicleDimensionsMM,
)


class TestBallisticsAndScoring(unittest.TestCase):
    def test_water_exit_breaching_feasible_at_cruise_speed(self):
        analyzer = WaterExitAnalyzer()
        ok = analyzer.evaluate_breach(approach_speed_m_s=2.4, pitch_deg=38.0, thrust_n=45.0)
        self.assertTrue(ok["breach_feasible"])
        self.assertGreater(ok["exit_speed_m_s"], 1.5)

        too_shallow = analyzer.evaluate_breach(approach_speed_m_s=2.4, pitch_deg=20.0, thrust_n=45.0)
        self.assertFalse(too_shallow["breach_feasible"])

    def test_model_rocket_ballistics_apogee_and_stability(self):
        rocket = ModelRocketBallistics(motor=MOTOR_PRESETS["ESTES_E12"])
        res = rocket.simulate_flight(launch_pitch_deg=45.0, wind_speed_m_s=1.5)
        self.assertTrue(res["is_statically_stable"])
        self.assertGreater(res["thrust_to_weight_ratio"], 3.0)
        self.assertGreater(res["apogee_m"], 20.0)
        self.assertGreater(res["downrange_impact_m"], 30.0)

    def test_2026_v16_dimension_bonus_and_thresholds(self):
        calc = Teknofest2026ScoreCalculator()

        # Compact vehicle gets full +30 dimension bonus
        compact = VehicleDimensionsMM(length_mm=800.0, diameter_mm=150.0)
        score = calc.compute_total_score(compact, report_score=250.0, stage1_score=300.0, stage2_base_score=400.0, stage2_completion_time_s=30.0)
        self.assertTrue(score["dimension_compliant"])
        self.assertEqual(score["dimension_bonus_pts"], 30.0)
        self.assertTrue(score["award_ranking_eligible"])
        self.assertGreater(score["total_score_pts"], 1000.0)

        # Oversized vehicle fails compliance
        oversized = VehicleDimensionsMM(length_mm=1050.0, diameter_mm=210.0)
        bad = calc.compute_total_score(oversized)
        self.assertFalse(bad["dimension_compliant"])
        self.assertFalse(bad["award_ranking_eligible"])
        self.assertEqual(bad["dimension_bonus_pts"], 0.0)

        # Failing Stage-1 threshold (<150 pts) blocks Stage-2 points
        low_s1 = calc.compute_total_score(compact, stage1_score=120.0, stage2_base_score=400.0)
        self.assertFalse(low_s1["stage1_qualified_for_stage2"])
        self.assertEqual(low_s1["stage2_base_pts"], 0.0)
        self.assertFalse(low_s1["award_ranking_eligible"])


if __name__ == "__main__":
    unittest.main()
