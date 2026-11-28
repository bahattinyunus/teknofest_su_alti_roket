"""
Hydrostatic Buoyancy, CG/CB Metacentric Stability, and Ballast Trim Analyzer
Computes:
- Component-by-component mass budget and 3D Center of Gravity (CG)
- Displaced water buoyancy in fresh pool (1000 kg/m^3) vs. seawater (1025 kg/m^3)
- Vertical metacentric stability margin BG = z_CG - z_CB (must be > 0 for upright stability)
- Static longitudinal trim pitch angle theta_trim
- Pre-launch vs. post-launch (Stage-2 rocket fired) buoyancy & CG shift
- Ballast mass recommendation to achieve competition-grade positive buoyancy (+1.5 N to +3.0 N)
"""

import math
from dataclasses import dataclass
from typing import Dict, Any, List, Optional


@dataclass
class MassComponent:
    name: str
    mass_kg: float
    x_m: float  # Longitudinal from nose (positive aft)
    y_m: float  # Lateral (positive starboard)
    z_m: float  # Vertical from hull centerline (positive downward in NED)
    is_expendable_payload: bool = False


class HydrostaticsTrimAnalyzer:
    GRAVITY = 9.80665

    def __init__(self,
                 hull_volume_m3: float = 0.00865,
                 cb_xyz_m: tuple = (0.39, 0.0, -0.008),
                 water_density_kg_m3: float = 1025.0):
        self.hull_volume_m3 = hull_volume_m3
        self.cb_x, self.cb_y, self.cb_z = cb_xyz_m
        self.rho = water_density_kg_m3
        self.components: List[MassComponent] = []

    def add_component(self, comp: MassComponent):
        self.components.append(comp)

    @classmethod
    def default_2026_vehicle(cls, water_density_kg_m3: float = 1025.0) -> "HydrostaticsTrimAnalyzer":
        """Reference 800mm x 150mm TEKNOFEST 2026 V1.6 compliant vehicle mass budget."""
        analyzer = cls(hull_volume_m3=0.00865, cb_xyz_m=(0.39, 0.0, -0.008), water_density_kg_m3=water_density_kg_m3)
        analyzer.components = [
            MassComponent("Pressure Hull (PMMA/Al)", 2.60, x_m=0.40, y_m=0.0, z_m=0.000),
            MassComponent("Nose Cone & Hatch Mechanism", 0.75, x_m=0.14, y_m=0.0, z_m=0.004),
            MassComponent("Model Rocket + Dry Pod", 0.35, x_m=0.26, y_m=0.0, z_m=-0.005, is_expendable_payload=True),
            MassComponent("4S 5000mAh Li-Po Battery", 0.58, x_m=0.38, y_m=0.0, z_m=0.032),
            MassComponent("Avionics Stack (STM32+ESP32+PCB)", 0.42, x_m=0.34, y_m=0.0, z_m=0.005),
            MassComponent("Tail Cone, BLDC Motor & Prop", 1.35, x_m=0.71, y_m=0.0, z_m=0.002),
            MassComponent("4x Servos & X-Rudder Fins", 0.55, x_m=0.66, y_m=0.0, z_m=0.000),
            MassComponent("Keel Lead Trim Ballast", 2.05, x_m=0.23, y_m=0.0, z_m=0.055),
        ]
        return analyzer

    def analyze(self, include_expendable_payload: bool = True, target_positive_buoyancy_n: float = 2.0) -> Dict[str, Any]:
        active = [c for c in self.components if include_expendable_payload or not c.is_expendable_payload]
        total_mass = sum(c.mass_kg for c in active)
        if total_mass <= 0.0:
            raise ValueError("Total vehicle mass must be positive.")

        cg_x = sum(c.mass_kg * c.x_m for c in active) / total_mass
        cg_y = sum(c.mass_kg * c.y_m for c in active) / total_mass
        cg_z = sum(c.mass_kg * c.z_m for c in active) / total_mass

        weight_n = total_mass * self.GRAVITY
        buoyancy_n = self.rho * self.hull_volume_m3 * self.GRAVITY
        net_buoyancy_n = buoyancy_n - weight_n  # > 0 means positively buoyant (floats up on power loss)

        # Vertical stability margin BG = z_CG - z_CB (>0 means CG is below CB -> self-righting)
        bg_vertical_m = cg_z - self.cb_z
        dx_cb_cg = cg_x - self.cb_x

        # Static longitudinal trim pitch angle (deg): positive = nose up
        # When CG is aft of CB (dx > 0), vehicle trims nose-up
        if abs(bg_vertical_m) > 1e-5:
            trim_pitch_deg = math.degrees(math.atan2(dx_cb_cg, abs(bg_vertical_m)))
        else:
            trim_pitch_deg = 0.0

        # Restoring righting moment at 30 deg roll/pitch
        righting_moment_30deg_nm = weight_n * bg_vertical_m * math.sin(math.radians(30.0))

        # Ballast delta needed (positive = add ballast, negative = remove ballast)
        ballast_delta_kg = (net_buoyancy_n - target_positive_buoyancy_n) / self.GRAVITY

        is_stable = (bg_vertical_m >= 0.010) and (abs(trim_pitch_deg) <= 15.0)
        is_recoverable = net_buoyancy_n > 0.5  # Must float to surface when power cuts (Stage 1 rule)

        return {
            "water_density_kg_m3": self.rho,
            "payload_included": include_expendable_payload,
            "total_mass_kg": round(total_mass, 3),
            "weight_n": round(weight_n, 2),
            "buoyancy_n": round(buoyancy_n, 2),
            "net_buoyancy_n": round(net_buoyancy_n, 2),
            "cg_xyz_m": (round(cg_x, 4), round(cg_y, 4), round(cg_z, 4)),
            "cb_xyz_m": (round(self.cb_x, 4), round(self.cb_y, 4), round(self.cb_z, 4)),
            "bg_vertical_mm": round(bg_vertical_m * 1000.0, 2),
            "static_trim_pitch_deg": round(trim_pitch_deg, 2),
            "righting_moment_30deg_nm": round(righting_moment_30deg_nm, 3),
            "recommended_ballast_delta_kg": round(ballast_delta_kg, 3),
            "hydrostatically_stable": is_stable,
            "positive_recovery_compliant": is_recoverable,
        }


if __name__ == "__main__":
    print("=== TEKNOFEST 2026 HYDROSTATIC BUOYANCY & TRIM ANALYSIS ===")
    for env, rho in [("Seawater (1025 kg/m3)", 1025.0), ("Fresh Pool (1000 kg/m3)", 1000.0)]:
        an = HydrostaticsTrimAnalyzer.default_2026_vehicle(water_density_kg_m3=rho)
        pre = an.analyze(include_expendable_payload=True)
        post = an.analyze(include_expendable_payload=False)
        print(f"\n[{env}]")
        print(
            f"  Pre-Launch  | Mass: {pre['total_mass_kg']}kg | Net Buoyancy: {pre['net_buoyancy_n']:+.2f}N | "
            f"BG: {pre['bg_vertical_mm']}mm | Trim: {pre['static_trim_pitch_deg']}° | Recoverable: {pre['positive_recovery_compliant']}"
        )
        print(
            f"  Post-Launch | Mass: {post['total_mass_kg']}kg | Net Buoyancy: {post['net_buoyancy_n']:+.2f}N | "
            f"BG: {post['bg_vertical_mm']}mm | Trim: {post['static_trim_pitch_deg']}°"
        )
