import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sim.closed_loop_6dof_sim import ClosedLoop6DoFMissionSimulator


class TestClosedLoop6DoFMission(unittest.TestCase):
    def test_stage1_6dof_mission_with_cross_current(self):
        sim = ClosedLoop6DoFMissionSimulator(mode=1, current_ned=(0.0, 0.12, 0.0))
        res = sim.run(max_duration_s=95.0, dt=0.02)
        self.assertTrue(res["completed"], f"Stage 1 failed at {res['final_stage']}")
        self.assertGreaterEqual(res["max_x_m"], 50.0)
        self.assertLess(res["max_cross_track_m"], 3.0)

    def test_stage2_6dof_yunuslama_and_safe_launch(self):
        sim = ClosedLoop6DoFMissionSimulator(mode=2)
        res = sim.run(max_duration_s=50.0, dt=0.02)
        self.assertTrue(res["completed"], f"Stage 2 failed at {res['final_stage']}")
        self.assertTrue(res["rocket_fired"])
        self.assertEqual(res["final_stage"], "ROCKET_LAUNCHED")
        self.assertGreaterEqual(res["max_x_m"], 30.0)
        self.assertGreaterEqual(res["final_telemetry"]["pitch_deg"], 30.0)

    def test_stage2_6dof_fault_tolerance_one_fin_jammed(self):
        # Disable Fin 1 (Top-Left) and verify X-Rudder still completes Stage 2 launch
        sim = ClosedLoop6DoFMissionSimulator(mode=2, disabled_fin_index=0)
        res = sim.run(max_duration_s=55.0, dt=0.02)
        self.assertTrue(res["completed"], f"Stage 2 with jammed fin failed at {res['final_stage']}")
        self.assertTrue(res["rocket_fired"])


if __name__ == "__main__":
    unittest.main()
