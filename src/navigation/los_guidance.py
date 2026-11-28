"""
Line-of-Sight (ILOS) Guidance, Fault-Tolerant X-Rudder Control Allocation,
and TEKNOFEST 2026 V1.6 Safe-to-Arm Interlock Module.

References:
- Fossen, T. I. (2011). Handbook of Marine Craft Hydrodynamics and Motion Control.
- TEKNOFEST 2026 Su Alti Roket Yarismasi Sartnamesi (V1.6).
"""

import math
import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


def wrap_angle_rad(angle_rad: float) -> float:
    """Wraps an angle in radians to [-pi, pi]."""
    return (angle_rad + math.pi) % (2.0 * math.pi) - math.pi


def wrap_angle_deg(angle_deg: float) -> float:
    """Wraps an angle in degrees to [-180, 180]."""
    return (angle_deg + 180.0) % 360.0 - 180.0


class ILOSGuidance:
    """
    Integral Line-of-Sight (ILOS) 3D Path-Following Guidance Law (Fossen 2011).
    Computes desired heading psi_d and desired pitch theta_d to converge onto a
    straight-line path segment between waypoints (x_k, y_k, z_k) and (x_{k+1}, y_{k+1}, z_{k+1}),
    while compensating for constant ocean/pool cross-currents via integral action.
    """

    def __init__(self,
                 lookahead_m: float = 4.0,
                 integral_gain: float = 0.05,
                 max_integral_m: float = 3.0,
                 max_pitch_cmd_deg: float = 22.0):
        self.delta = max(0.5, lookahead_m)
        self.kappa = integral_gain
        self.max_y_int = max_integral_m
        self.max_pitch_cmd_deg = max_pitch_cmd_deg
        self.y_int = 0.0

    def reset(self):
        self.y_int = 0.0

    def compute_guidance(self,
                         pos_ned: Tuple[float, float, float],
                         wp_start: Tuple[float, float, float],
                         wp_end: Tuple[float, float, float],
                         dt: float = 0.02) -> Dict[str, float]:
        """
        Computes desired heading (deg), desired pitch (deg), cross-track error (m),
        and distance to target waypoint (m).
        """
        x, y, z = pos_ned
        x0, y0, z0 = wp_start
        x1, y1, z1 = wp_end

        dx = x1 - x0
        dy = y1 - y0
        dz = z1 - z0
        seg_len_xy = math.hypot(dx, dy)
        path_angle = math.atan2(dy, dx) if seg_len_xy > 1e-6 else 0.0

        # Along-track (s) and cross-track (y_e) errors in path-tangential frame
        rx = x - x0
        ry = y - y0
        along_track = rx * math.cos(path_angle) + ry * math.sin(path_angle)
        cross_track = -rx * math.sin(path_angle) + ry * math.cos(path_angle)

        # Integral update with anti-windup (only integrate when near segment)
        y_int_dot = (self.delta * cross_track) / (self.delta ** 2 + (cross_track + self.kappa * self.y_int) ** 2)
        self.y_int = max(-self.max_y_int, min(self.max_y_int, self.y_int + y_int_dot * dt))

        # ILOS desired heading in NED (rad)
        psi_d = wrap_angle_rad(path_angle - math.atan2(cross_track + self.kappa * self.y_int, self.delta))

        # Depth / vertical LOS pitch command (NED z positive downward, +pitch = nose up)
        dist_remaining_xy = math.hypot(x1 - x, y1 - y)
        target_z = z1
        z_err = target_z - z  # >0 means need to dive (negative pitch)
        # Positive pitch climbs (reduces depth z), so pitch_d = -atan2(z_err, lookahead)
        theta_d_rad = -math.atan2(z_err, max(2.0, self.delta * 0.75))
        theta_d_deg = max(-self.max_pitch_cmd_deg, min(self.max_pitch_cmd_deg, math.degrees(theta_d_rad)))

        dist_3d = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2 + (z1 - z) ** 2)

        return {
            "desired_heading_deg": math.degrees(psi_d),
            "desired_pitch_deg": theta_d_deg,
            "cross_track_error_m": cross_track,
            "along_track_m": along_track,
            "distance_xy_m": dist_remaining_xy,
            "distance_3d_m": dist_3d,
            "depth_error_m": z_err
        }


class FaultTolerantControlAllocator:
    """
    Control Allocation for 4-fin Underwater Rocket (X-Rudder or Cruciform).
    Uses Moore-Penrose pseudoinverse over the active fin effectiveness matrix B_eff,
    enabling automatic fault-tolerant reallocation when 1 fin is jammed/disabled.
    """

    def __init__(self,
                 config: str = "X_RUDDER",
                 max_angle_deg: float = 25.0,
                 max_slew_rate_deg_s: float = 150.0):
        self.config = config.upper()
        self.max_angle_deg = max_angle_deg
        self.max_slew_rate_deg_s = max_slew_rate_deg_s
        self.fin_active = np.array([True, True, True, True], dtype=bool)
        self.current_angles_deg = np.zeros(4, dtype=np.float64)

        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        if self.config == "CRUCIFORM":
            # Rows: [pitch, yaw, roll], Cols: [Fin1(Top), Fin2(Bottom), Fin3(Left), Fin4(Right)]
            self.B_nominal = np.array([
                [0.0, 0.0, 1.0,  1.0],
                [1.0, 1.0, 0.0,  0.0],
                [0.0, 0.0, 1.0, -1.0]
            ], dtype=np.float64)
        else:
            # X-Rudder: matches SixDoFUnderwaterRocket & firmware ControlAllocator
            # Rows: [pitch, yaw, roll], Cols: [Fin1(TL), Fin2(TR), Fin3(BL), Fin4(BR)]
            self.B_nominal = inv_sqrt2 * np.array([
                [ 1.0,  1.0, -1.0, -1.0],
                [-1.0,  1.0, -1.0,  1.0],
                [ 1.0, -1.0, -1.0,  1.0]
            ], dtype=np.float64)

        self._rebuild_pinv()

    def _rebuild_pinv(self):
        # Mask columns for failed/jammed fins
        mask = self.fin_active.astype(np.float64)
        B_eff = self.B_nominal * mask[np.newaxis, :]
        # Scale normalization so nominal 4-fin unit command maps to ~max_angle_deg / sqrt(2)
        self.B_pinv = np.linalg.pinv(B_eff)
        # Nominal gain factor: for X-rudder, pinv(B_nom) has entries +-1/(2*sqrt(2)) = 0.3535,
        # so scaling by 2.0 maps unit virtual torque tau=1.0 to +-0.707 * max_angle_deg (matching firmware)
        self._scale = 2.0 if self.config == "X_RUDDER" else 2.0

    def set_fin_health(self, fin_index: int, is_healthy: bool):
        if 0 <= fin_index < 4:
            self.fin_active[fin_index] = bool(is_healthy)
            self._rebuild_pinv()

    def reset(self):
        self.current_angles_deg[:] = 0.0

    def allocate(self,
                 tau_pitch: float,
                 tau_yaw: float,
                 tau_roll: float = 0.0,
                 dt: float = 0.02) -> np.ndarray:
        """
        Maps normalized virtual torque commands [-1, 1] to physical fin deflections (deg)
        with slew-rate limiting and hard saturation.
        """
        if dt <= 0.0:
            dt = 0.02

        tau = np.clip(np.array([tau_pitch, tau_yaw, tau_roll], dtype=np.float64), -1.0, 1.0)
        target_angles = (self.B_pinv @ tau) * self._scale * self.max_angle_deg
        target_angles = np.where(self.fin_active, target_angles, 0.0)
        target_angles = np.clip(target_angles, -self.max_angle_deg, self.max_angle_deg)

        max_step = self.max_slew_rate_deg_s * dt
        delta = np.clip(target_angles - self.current_angles_deg, -max_step, max_step)
        self.current_angles_deg = np.clip(
            self.current_angles_deg + delta, -self.max_angle_deg, self.max_angle_deg
        )
        return self.current_angles_deg.copy()


@dataclass
class SafetyInterlockStatus:
    motor_arming_allowed: bool
    pinger_warning_active: bool
    rocket_fire_allowed: bool
    checks: Dict[str, bool] = field(default_factory=dict)
    blocking_reasons: List[str] = field(default_factory=list)


class SafeToArmInterlock:
    """
    TEKNOFEST 2026 V1.6 Safety & Safe-to-Arm Interlock Verifier.
    Enforces:
    - Motor cannot energize until >= 60.0s after power-on
    - Acoustic pinger/buzzer activates >= 10.0s before motor movement (t >= 50.0s)
    - Rocket ignition requires:
        * Surface depth < 0.05 m sustained for >= surface_debounce_s
        * Launch pitch angle >= 30.0 deg
        * Roll angle within +-25.0 deg
        * Mechanical hatch confirmed open
        * Emergency stop clear
        * Post-power-on lockout satisfied
    """

    def __init__(self,
                 power_on_lockout_s: float = 60.0,
                 pinger_lead_s: float = 10.0,
                 max_surface_depth_m: float = 0.05,
                 min_launch_pitch_deg: float = 30.0,
                 max_launch_roll_deg: float = 25.0,
                 surface_debounce_s: float = 0.25):
        self.power_on_lockout_s = power_on_lockout_s
        self.pinger_lead_s = pinger_lead_s
        self.max_surface_depth_m = max_surface_depth_m
        self.min_launch_pitch_deg = min_launch_pitch_deg
        self.max_launch_roll_deg = max_launch_roll_deg
        self.surface_debounce_s = surface_debounce_s
        self._surface_timer_s = 0.0

    def reset(self):
        self._surface_timer_s = 0.0

    def evaluate(self,
                 elapsed_since_power_on_s: float,
                 depth_m: float,
                 pitch_deg: float,
                 roll_deg: float,
                 hatch_open: bool,
                 estop_triggered: bool = False,
                 dt: float = 0.02) -> SafetyInterlockStatus:
        lockout_ok = elapsed_since_power_on_s >= self.power_on_lockout_s
        pinger_active = (
            not estop_triggered
            and elapsed_since_power_on_s >= (self.power_on_lockout_s - self.pinger_lead_s)
        )
        motor_ok = lockout_ok and (not estop_triggered)

        depth_ok = depth_m < self.max_surface_depth_m
        if depth_ok:
            self._surface_timer_s += max(0.0, dt)
        else:
            self._surface_timer_s = 0.0

        surface_debounced = self._surface_timer_s >= self.surface_debounce_s
        pitch_ok = pitch_deg >= self.min_launch_pitch_deg
        roll_ok = abs(roll_deg) <= self.max_launch_roll_deg
        estop_ok = not estop_triggered

        checks = {
            "estop_clear": estop_ok,
            "lockout_60s_elapsed": lockout_ok,
            "surface_depth_lt_5cm": depth_ok,
            "surface_debounced": surface_debounced,
            "pitch_ge_30deg": pitch_ok,
            "roll_within_25deg": roll_ok,
            "hatch_open": bool(hatch_open),
        }

        reasons = [name for name, passed in checks.items() if not passed]
        fire_allowed = all(checks.values())

        return SafetyInterlockStatus(
            motor_arming_allowed=motor_ok,
            pinger_warning_active=pinger_active,
            rocket_fire_allowed=fire_allowed,
            checks=checks,
            blocking_reasons=reasons,
        )
