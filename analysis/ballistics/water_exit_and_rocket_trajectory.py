"""
Stage-2 Water-to-Air Phase Transition & Model Rocket Ballistic Trajectory Analyzer
Models:
1. Water-exit breaching momentum & minimum surge velocity check to clear the free surface
   at >= 30 deg pitch without tail-slap or hydro-stall.
2. Atmospheric 2-DoF model rocket flight dynamics (powered burn with variable mass,
   quadratic aerodynamic drag, wind drift, apogee altitude, and downrange impact).
3. Barrowman-inspired static stability margin check (calibers).
"""

import math
from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class RocketMotorSpec:
    name: str
    avg_thrust_n: float
    burn_time_s: float
    propellant_mass_kg: float
    casing_mass_kg: float


MOTOR_PRESETS: Dict[str, RocketMotorSpec] = {
    "ESTES_D12": RocketMotorSpec("Estes D12-5", avg_thrust_n=10.2, burn_time_s=1.65, propellant_mass_kg=0.0211, casing_mass_kg=0.0238),
    "ESTES_E12": RocketMotorSpec("Estes E12-6", avg_thrust_n=12.0, burn_time_s=2.45, propellant_mass_kg=0.0359, casing_mass_kg=0.0281),
    "ESTES_F15": RocketMotorSpec("Estes F15-6", avg_thrust_n=15.0, burn_time_s=3.45, propellant_mass_kg=0.0600, casing_mass_kg=0.0410),
    "CESARONI_G54": RocketMotorSpec("Cesaroni G54", avg_thrust_n=54.0, burn_time_s=2.10, propellant_mass_kg=0.0680, casing_mass_kg=0.0550),
}


class WaterExitAnalyzer:
    """Evaluates underwater vehicle breaching feasibility for Stage-2 Yunuslama."""

    def __init__(self,
                 vehicle_mass_kg: float = 8.5,
                 hull_diameter_m: float = 0.15,
                 hull_length_m: float = 0.80,
                 bg_vertical_m: float = 0.025,
                 water_density_kg_m3: float = 1025.0):
        self.m = vehicle_mass_kg
        self.D = hull_diameter_m
        self.L = hull_length_m
        self.bg = bg_vertical_m
        self.rho = water_density_kg_m3
        self.g = 9.80665

    def evaluate_breach(self,
                        approach_speed_m_s: float,
                        pitch_deg: float = 38.0,
                        launch_depth_m: float = 1.5,
                        thrust_n: float = 40.0) -> Dict[str, Any]:
        """
        Computes kinetic + propulsive energy margin to climb from launch_depth_m
        and breach the water surface nose-first with >= 30 deg attitude.
        """
        pitch_rad = math.radians(pitch_deg)
        # Surge added mass (~5%) + nose emergence drag energy loss
        m_eff = self.m * 1.05
        climb_dist_m = launch_depth_m / max(0.25, math.sin(pitch_rad))

        frontal_area = math.pi * ((self.D / 2.0) ** 2)
        drag_avg = 0.5 * self.rho * (approach_speed_m_s ** 2) * frontal_area * 0.22
        # Hydrostatic restoring torque opposing pitch-up
        restoring_moment_nm = self.m * self.g * self.bg * math.sin(pitch_rad)

        ke_initial_j = 0.5 * m_eff * (approach_speed_m_s ** 2)
        net_work_j = (thrust_n - drag_avg) * climb_dist_m
        # Approximate surface-tension & splashdown shedding penalty
        breach_loss_j = 0.25 * self.rho * frontal_area * (0.30 * self.L) * (approach_speed_m_s ** 2) * 0.5
        ke_at_surface_j = ke_initial_j + net_work_j - breach_loss_j

        exit_speed_m_s = math.sqrt(max(0.0, 2.0 * ke_at_surface_j / m_eff))
        # Nose emergence height above waterline (ballistic free-rise)
        nose_clear_m = ((exit_speed_m_s * math.sin(pitch_rad)) ** 2) / (2.0 * self.g)

        feasible = (pitch_deg >= 30.0) and (exit_speed_m_s >= 1.2) and (nose_clear_m >= 0.08)
        return {
            "approach_speed_m_s": round(approach_speed_m_s, 2),
            "pitch_deg": round(pitch_deg, 1),
            "climb_distance_m": round(climb_dist_m, 2),
            "restoring_moment_nm": round(restoring_moment_nm, 2),
            "exit_speed_m_s": round(exit_speed_m_s, 2),
            "nose_clearance_m": round(nose_clear_m, 3),
            "breach_feasible": feasible,
        }


class ModelRocketBallistics:
    """
    2-DoF Atmospheric Trajectory & Stability Calculator for the payload model rocket
    launched from the surfaced underwater rocket pod.
    """

    def __init__(self,
                 dry_airframe_mass_kg: float = 0.22,
                 rocket_diameter_m: float = 0.042,
                 drag_cd: float = 0.48,
                 cg_from_nose_m: float = 0.24,
                 cp_from_nose_m: float = 0.31,
                 motor: RocketMotorSpec = MOTOR_PRESETS["ESTES_E12"],
                 air_density_kg_m3: float = 1.225):
        self.m_airframe = dry_airframe_mass_kg
        self.D = rocket_diameter_m
        self.area = math.pi * ((self.D / 2.0) ** 2)
        self.cd = drag_cd
        self.cg_m = cg_from_nose_m
        self.cp_m = cp_from_nose_m
        self.motor = motor
        self.rho_air = air_density_kg_m3
        self.g = 9.80665

    def static_stability_margin_calibers(self) -> float:
        """Static margin = (CP - CG) / D. Stable rockets typically target 1.0 - 2.5 calibers."""
        return (self.cp_m - self.cg_m) / self.D

    def simulate_flight(self,
                        launch_pitch_deg: float = 45.0,
                        wind_speed_m_s: float = 0.0,
                        dt: float = 0.005,
                        max_time_s: float = 25.0) -> Dict[str, Any]:
        """Simulates powered ascent, burnout, coast to apogee, and ballistic impact."""
        theta = math.radians(launch_pitch_deg)
        x = 0.0
        z = 0.0  # altitude above sea surface (positive up)
        vx = 0.0
        vz = 0.0

        m_wet = self.m_airframe + self.motor.casing_mass_kg + self.motor.propellant_mass_kg
        m_dry = self.m_airframe + self.motor.casing_mass_kg
        mass_flow = self.motor.propellant_mass_kg / max(1e-4, self.motor.burn_time_s)

        t = 0.0
        apogee_m = 0.0
        apogee_time_s = 0.0
        max_speed_m_s = 0.0
        burnout_speed_m_s = 0.0
        burnout_alt_m = 0.0
        burnout_recorded = False
        trajectory: List[Dict[str, float]] = []

        while t < max_time_s:
            if t <= self.motor.burn_time_s:
                thrust = self.motor.avg_thrust_n
                m = max(m_dry, m_wet - mass_flow * t)
            else:
                thrust = 0.0
                m = m_dry
                if not burnout_recorded:
                    burnout_speed_m_s = math.hypot(vx, vz)
                    burnout_alt_m = z
                    burnout_recorded = True

            # Relative airspeed (wind blows along +x)
            vx_rel = vx - wind_speed_m_s
            vz_rel = vz
            v_rel = math.hypot(vx_rel, vz_rel)

            # Orientation follows velocity vector once moving off the launch tube (> 3 m/s)
            if v_rel > 3.0:
                flight_angle = math.atan2(vz_rel, vx_rel)
            else:
                flight_angle = theta

            drag = 0.5 * self.rho_air * (v_rel ** 2) * self.area * self.cd
            fx = thrust * math.cos(flight_angle) - (drag * (vx_rel / v_rel) if v_rel > 1e-6 else 0.0)
            fz = thrust * math.sin(flight_angle) - (drag * (vz_rel / v_rel) if v_rel > 1e-6 else 0.0) - m * self.g

            ax = fx / m
            az = fz / m

            vx += ax * dt
            vz += az * dt
            x += vx * dt
            z += vz * dt
            t += dt

            speed = math.hypot(vx, vz)
            if speed > max_speed_m_s:
                max_speed_m_s = speed
            if z > apogee_m:
                apogee_m = z
                apogee_time_s = t

            if int(round(t / dt)) % 20 == 0:
                trajectory.append({
                    "t_s": round(t, 2),
                    "x_m": round(x, 2),
                    "alt_m": round(max(0.0, z), 2),
                    "speed_m_s": round(speed, 2),
                })

            if t > 0.2 and z <= 0.0:
                break

        twr = self.motor.avg_thrust_n / (m_wet * self.g)
        calibers = self.static_stability_margin_calibers()

        return {
            "motor": self.motor.name,
            "launch_pitch_deg": launch_pitch_deg,
            "thrust_to_weight_ratio": round(twr, 2),
            "stability_margin_calibers": round(calibers, 2),
            "is_statically_stable": 1.0 <= calibers <= 3.0,
            "burnout_speed_m_s": round(burnout_speed_m_s, 2),
            "burnout_altitude_m": round(burnout_alt_m, 2),
            "apogee_m": round(apogee_m, 2),
            "apogee_time_s": round(apogee_time_s, 2),
            "max_speed_m_s": round(max_speed_m_s, 2),
            "downrange_impact_m": round(x, 2),
            "flight_time_s": round(t, 2),
            "trajectory_samples": trajectory,
        }


if __name__ == "__main__":
    exit_an = WaterExitAnalyzer()
    print("=== STAGE-2 WATER-EXIT BREACHING ANALYSIS ===")
    print(exit_an.evaluate_breach(approach_speed_m_s=2.4, pitch_deg=38.0))

    print("\n=== STAGE-2 MODEL ROCKET BALLISTIC TRAJECTORY ===")
    for key, spec in MOTOR_PRESETS.items():
        sim = ModelRocketBallistics(motor=spec)
        res = sim.simulate_flight(launch_pitch_deg=42.0, wind_speed_m_s=2.0)
        print(
            f"{res['motor']:14s} | TWR: {res['thrust_to_weight_ratio']:4.1f} | "
            f"Margin: {res['stability_margin_calibers']} cal | "
            f"Apogee: {res['apogee_m']:6.1f}m | Range: {res['downrange_impact_m']:6.1f}m"
        )
