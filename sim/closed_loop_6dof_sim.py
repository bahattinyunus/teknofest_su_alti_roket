"""
Closed-Loop 6-DoF Autonomous Mission Simulator (SIL - Software-in-the-Loop)
Integrates:
- SixDoFUnderwaterRocket (RK4 + Coriolis + Damping + Restoring + Currents)
- ILOSGuidance (3D Integral Line-of-Sight path following)
- Cascaded PID Controllers (Pitch, Heading/Yaw, Roll)
- FaultTolerantControlAllocator (X-Rudder with single-fin fault reallocation)
- SafeToArmInterlock (TEKNOFEST 2026 V1.6 safety compliance)
"""

import math
import os
import sys
import numpy as np
from typing import Dict, Any, List, Optional, Tuple

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from sim.six_dof_dynamics import SixDoFUnderwaterRocket
from src.navigation.pid_controller import PIDController
from src.navigation.los_guidance import (
    ILOSGuidance,
    FaultTolerantControlAllocator,
    SafeToArmInterlock,
    wrap_angle_deg,
)


class ClosedLoop6DoFMissionSimulator:
    def __init__(self,
                 mode: int = 1,
                 fin_config: str = "X_RUDDER",
                 current_ned: Optional[Tuple[float, float, float]] = None,
                 disabled_fin_index: Optional[int] = None,
                 target_depth_m: float = 1.5,
                 cruise_thrust_n: float = 65.0):
        self.mode = mode  # 1: Stage-1 (50m out & return), 2: Stage-2 (30m + yunuslama + fire)
        self.target_depth_m = target_depth_m
        self.cruise_thrust_n = cruise_thrust_n
        self.current_ned = np.array(current_ned, dtype=np.float64) if current_ned is not None else None

        self.vehicle = SixDoFUnderwaterRocket(length_m=0.80, diameter_m=0.15)
        self.guidance = ILOSGuidance(lookahead_m=4.5, integral_gain=0.04, max_pitch_cmd_deg=20.0)
        self.allocator = FaultTolerantControlAllocator(config=fin_config, max_angle_deg=22.0)
        if disabled_fin_index is not None:
            self.allocator.set_fin_health(disabled_fin_index, False)

        # Cascaded attitude PIDs mapping angle error (deg) -> normalized torque [-1, 1]
        self.pitch_pid = PIDController(kp=0.055, ki=0.008, kd=0.018, min_output=-1.0, max_output=1.0, derivative_on_measurement=True)
        self.yaw_pid = PIDController(kp=0.040, ki=0.004, kd=0.014, min_output=-1.0, max_output=1.0, derivative_on_measurement=True)
        self.roll_pid = PIDController(kp=0.045, ki=0.002, kd=0.012, min_output=-1.0, max_output=1.0, derivative_on_measurement=True)

        # 2026 V1.6 Safety Interlock (simulation starts after 60s bench/pool lockout)
        self.interlock = SafeToArmInterlock(
            power_on_lockout_s=60.0,
            max_surface_depth_m=0.05,
            min_launch_pitch_deg=30.0,
            max_launch_roll_deg=25.0,
            surface_debounce_s=0.15,
        )

        self.time_elapsed = 0.0
        self.log: List[Dict[str, Any]] = []

    def run(self, max_duration_s: float = 95.0, dt: float = 0.02) -> Dict[str, Any]:
        # Initial pool start condition: 2.0m depth per 2026 V1.6 Stage 1, 1.5m for Stage 2
        start_depth = 2.0 if self.mode == 1 else self.target_depth_m
        self.vehicle.eta = np.array([0.0, 0.0, start_depth, 0.0, 0.0, 0.0], dtype=np.float64)
        self.vehicle.nu = np.array([0.5, 0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64)

        self.time_elapsed = 0.0
        self.log.clear()
        self.guidance.reset()
        self.allocator.reset()
        self.interlock.reset()
        self.pitch_pid.reset()
        self.yaw_pid.reset()
        self.roll_pid.reset()

        stage = "CRUISE_OUT" if self.mode == 1 else "CRUISE_30M"
        hatch_open = False
        rocket_fired = False
        completed = False
        max_x_reached = 0.0
        max_cross_track = 0.0

        wp_start = (0.0, 0.0, self.target_depth_m)
        wp_end = (55.0, 0.0, self.target_depth_m) if self.mode == 1 else (32.0, 0.0, self.target_depth_m)

        steps = int(max_duration_s / dt)
        for step_idx in range(steps):
            telem = self.vehicle.get_telemetry()
            x, y, z = float(self.vehicle.eta[0]), float(self.vehicle.eta[1]), float(self.vehicle.eta[2])
            roll_deg = math.degrees(float(self.vehicle.eta[3]))
            pitch_deg = math.degrees(float(self.vehicle.eta[4]))
            yaw_deg = math.degrees(float(self.vehicle.eta[5]))

            max_x_reached = max(max_x_reached, x)

            thrust = self.cruise_thrust_n
            desired_pitch_deg = 0.0
            desired_heading_deg = 0.0

            if self.mode == 1:
                if stage == "CRUISE_OUT":
                    g = self.guidance.compute_guidance((x, y, z), wp_start, wp_end, dt)
                    desired_heading_deg = g["desired_heading_deg"]
                    desired_pitch_deg = g["desired_pitch_deg"]
                    max_cross_track = max(max_cross_track, abs(g["cross_track_error_m"]))
                    if x >= 50.0:
                        stage = "TURN_180"
                        self.guidance.reset()
                        wp_start = (x, y, self.target_depth_m)
                        wp_end = (5.0, 0.0, self.target_depth_m)

                elif stage == "TURN_180":
                    desired_heading_deg = 180.0
                    # Maintain target depth during U-turn
                    z_err = self.target_depth_m - z
                    desired_pitch_deg = max(-15.0, min(15.0, -z_err * 10.0))
                    heading_err = abs(wrap_angle_deg(180.0 - yaw_deg))
                    if heading_err < 25.0:
                        stage = "RETURN_CRUISE"
                        self.guidance.reset()
                        wp_start = (x, y, self.target_depth_m)
                        wp_end = (0.0, 0.0, self.target_depth_m)

                elif stage == "RETURN_CRUISE":
                    g = self.guidance.compute_guidance((x, y, z), wp_start, wp_end, dt)
                    desired_heading_deg = g["desired_heading_deg"]
                    desired_pitch_deg = g["desired_pitch_deg"]
                    if x <= 10.0:
                        stage = "SURFACE_RECOVERY"
                        thrust = 0.0

                elif stage == "SURFACE_RECOVERY":
                    thrust = 0.0
                    desired_pitch_deg = 15.0
                    desired_heading_deg = yaw_deg
                    if z <= 0.15 or self.vehicle.nu[0] < 0.25:
                        stage = "COMPLETE"
                        completed = True
                        break

            else:  # Mode 2: 30m cruise -> Yunuslama (+35 deg pitch-up) -> Surface -> Safe-to-Arm -> Fire
                if stage == "CRUISE_30M":
                    g = self.guidance.compute_guidance((x, y, z), wp_start, wp_end, dt)
                    desired_heading_deg = g["desired_heading_deg"]
                    desired_pitch_deg = g["desired_pitch_deg"]
                    max_cross_track = max(max_cross_track, abs(g["cross_track_error_m"]))
                    if x >= 30.0:
                        stage = "YUNUSLAMA_PITCH_UP"

                elif stage == "YUNUSLAMA_PITCH_UP":
                    desired_heading_deg = 0.0
                    desired_pitch_deg = 40.0
                    thrust = self.cruise_thrust_n * 1.15  # maintain momentum through surface
                    if z <= 0.04:
                        stage = "SURFACE_HOLD_AND_FIRE"
                        hatch_open = True

                elif stage == "SURFACE_HOLD_AND_FIRE":
                    desired_heading_deg = 0.0
                    desired_pitch_deg = 38.0
                    thrust = 15.0  # light trim thrust to hold nose-up attitude at surface
                    safety = self.interlock.evaluate(
                        elapsed_since_power_on_s=60.0 + self.time_elapsed,
                        depth_m=z,
                        pitch_deg=pitch_deg,
                        roll_deg=roll_deg,
                        hatch_open=hatch_open,
                        estop_triggered=False,
                        dt=dt,
                    )
                    if safety.rocket_fire_allowed:
                        rocket_fired = True
                        stage = "ROCKET_LAUNCHED"
                        completed = True
                        break

            # Compute attitude control torques
            self.pitch_pid.setpoint = desired_pitch_deg
            tau_pitch = self.pitch_pid.update(pitch_deg, dt=dt)

            heading_err_deg = wrap_angle_deg(desired_heading_deg - yaw_deg)
            self.yaw_pid.setpoint = 0.0
            # Pass -heading_err_deg so error = setpoint - meas = +heading_err_deg
            tau_yaw = self.yaw_pid.update(-heading_err_deg, dt=dt)

            self.roll_pid.setpoint = 0.0
            tau_roll = self.roll_pid.update(roll_deg, dt=dt)

            fin_angles = self.allocator.allocate(tau_pitch, tau_yaw, tau_roll, dt=dt)
            self.vehicle.step(dt, thrust, fin_angles, current_ned=self.current_ned)
            self.time_elapsed += dt

            if step_idx % 5 == 0:  # log at 10 Hz
                entry = {
                    "t": round(self.time_elapsed, 2),
                    "stage": stage,
                    "thrust_n": round(thrust, 1),
                    "fin_angles_deg": [round(float(a), 1) for a in fin_angles],
                    "hatch_open": hatch_open,
                    "rocket_fired": rocket_fired,
                }
                entry.update(telem)
                self.log.append(entry)

        return {
            "mode": self.mode,
            "completed": completed,
            "final_stage": stage,
            "elapsed_s": round(self.time_elapsed, 2),
            "max_x_m": round(max_x_reached, 2),
            "max_cross_track_m": round(max_cross_track, 2),
            "rocket_fired": rocket_fired,
            "final_telemetry": self.vehicle.get_telemetry(),
        }


if __name__ == "__main__":
    print("=== CLOSED-LOOP 6-DoF SIL MISSION SIMULATOR ===")
    for mode in (1, 2):
        sim = ClosedLoop6DoFMissionSimulator(mode=mode, current_ned=(0.0, 0.15, 0.0))
        res = sim.run()
        print(
            f"Mode {mode} | Completed: {res['completed']} | Stage: {res['final_stage']} | "
            f"Time: {res['elapsed_s']}s | MaxX: {res['max_x_m']}m | "
            f"MaxYErr: {res['max_cross_track_m']}m | Fired: {res['rocket_fired']}"
        )
