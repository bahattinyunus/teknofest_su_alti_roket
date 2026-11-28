import unittest
import os
import sys
import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.navigation.los_guidance import (
    ILOSGuidance,
    FaultTolerantControlAllocator,
    SafeToArmInterlock,
)


class TestLOSGuidanceAndSafety(unittest.TestCase):
    def test_ilos_steers_back_to_path(self):
        ilos = ILOSGuidance(lookahead_m=4.0, integral_gain=0.05)
        # Path along +X from (0,0,1.5) to (50,0,1.5); vehicle is offset +2.0m in +Y (right)
        g = ilos.compute_guidance(pos_ned=(10.0, 2.0, 1.5), wp_start=(0.0, 0.0, 1.5), wp_end=(50.0, 0.0, 1.5), dt=0.05)
        self.assertGreater(g["cross_track_error_m"], 1.9)
        # Should command negative heading (turn left toward y=0)
        self.assertLess(g["desired_heading_deg"], -15.0)
        self.assertAlmostEqual(g["desired_pitch_deg"], 0.0, places=2)

    def test_ilos_dives_when_above_target_depth(self):
        ilos = ILOSGuidance(lookahead_m=4.0)
        g = ilos.compute_guidance(pos_ned=(5.0, 0.0, 0.5), wp_start=(0.0, 0.0, 1.5), wp_end=(50.0, 0.0, 1.5), dt=0.05)
        # Target depth 1.5m > current 0.5m -> dive -> negative pitch command
        self.assertLess(g["desired_pitch_deg"], -5.0)

    def test_fault_tolerant_allocator_reallocation_with_jammed_fin(self):
        alloc = FaultTolerantControlAllocator(config="X_RUDDER", max_angle_deg=25.0, max_slew_rate_deg_s=1000.0)
        # Disable Fin 1 (index 0)
        alloc.set_fin_health(0, False)
        angles = alloc.allocate(tau_pitch=0.5, tau_yaw=0.0, tau_roll=0.0, dt=0.1)
        # Jammed fin must be 0, remaining 3 fins compensate to preserve pitch moment
        self.assertAlmostEqual(angles[0], 0.0, places=4)
        self.assertGreater(angles[1], 0.0)
        self.assertLess(angles[2], 0.0)
        # Check net achieved pitch torque via B_nominal
        achieved = alloc.B_nominal @ (angles / (alloc._scale * alloc.max_angle_deg))
        self.assertAlmostEqual(achieved[0], 0.5, places=2)
        self.assertAlmostEqual(achieved[1], 0.0, places=2)

    def test_safe_to_arm_interlock_2026_v16(self):
        interlock = SafeToArmInterlock(
            power_on_lockout_s=60.0,
            pinger_lead_s=10.0,
            max_surface_depth_m=0.05,
            min_launch_pitch_deg=30.0,
            max_launch_roll_deg=25.0,
            surface_debounce_s=0.10,
        )

        # At t=45s: lockout active, pinger not yet active
        s1 = interlock.evaluate(45.0, depth_m=0.0, pitch_deg=40.0, roll_deg=0.0, hatch_open=True, dt=0.05)
        self.assertFalse(s1.motor_arming_allowed)
        self.assertFalse(s1.pinger_warning_active)
        self.assertFalse(s1.rocket_fire_allowed)

        # At t=55s: pinger warning active (10s before 60s), motor still locked
        s2 = interlock.evaluate(55.0, depth_m=1.5, pitch_deg=0.0, roll_deg=0.0, hatch_open=False, dt=0.05)
        self.assertTrue(s2.pinger_warning_active)
        self.assertFalse(s2.motor_arming_allowed)

        # At t=75s submerged: motor allowed, rocket fire strictly blocked
        s3 = interlock.evaluate(75.0, depth_m=0.5, pitch_deg=38.0, roll_deg=0.0, hatch_open=True, dt=0.05)
        self.assertTrue(s3.motor_arming_allowed)
        self.assertFalse(s3.rocket_fire_allowed)
        self.assertIn("surface_depth_lt_5cm", s3.blocking_reasons)

        # At t=80s surfaced, pitch >= 30, roll OK, hatch open -> allowed after debounce
        interlock.evaluate(80.0, depth_m=0.02, pitch_deg=36.0, roll_deg=5.0, hatch_open=True, dt=0.06)
        s4 = interlock.evaluate(80.06, depth_m=0.02, pitch_deg=36.0, roll_deg=5.0, hatch_open=True, dt=0.06)
        self.assertTrue(s4.rocket_fire_allowed)
        self.assertEqual(s4.blocking_reasons, [])

        # E-stop overrides everything
        s5 = interlock.evaluate(80.12, depth_m=0.02, pitch_deg=36.0, roll_deg=5.0, hatch_open=True, estop_triggered=True, dt=0.06)
        self.assertFalse(s5.motor_arming_allowed)
        self.assertFalse(s5.rocket_fire_allowed)


if __name__ == "__main__":
    unittest.main()
