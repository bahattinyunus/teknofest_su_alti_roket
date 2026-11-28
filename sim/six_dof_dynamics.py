"""
6-Degrees-of-Freedom (6-DoF) Nonlinear Hydrodynamic Vehicle Dynamics
Implements the Fossen (2011) Marine Vehicle Equations of Motion:
M * nu_dot + C(nu_r)*nu_r + D(nu_r)*nu_r + g(eta) = tau

Accounts for:
- Rigid-body mass and fluid added mass (M_RB + M_A)
- Rigid-body and added-mass Coriolis-centripetal matrices C_RB(nu) + C_A(nu_r)
- Ocean/pool current disturbance via relative velocity nu_r = nu - nu_c
- Linear and quadratic hydrodynamic damping (D_linear + D_nonlinear)
- Hydrostatic restoring forces (Weight W vs Buoyancy B with CG/CB offsets)
- Actuation wrench tau from main propeller (with optional reaction torque) and
  4x control fins (X-Rudder / Cruciform) with nonlinear stall modeling
- 4th-Order Runge-Kutta (RK4) numerical integration
"""

import math
import numpy as np
from typing import Dict, Any, Optional


def _skew(v: np.ndarray) -> np.ndarray:
    """Returns the 3x3 skew-symmetric cross-product matrix S(v)."""
    return np.array([
        [0.0, -v[2], v[1]],
        [v[2], 0.0, -v[0]],
        [-v[1], v[0], 0.0]
    ], dtype=np.float64)


class SixDoFUnderwaterRocket:
    def __init__(self,
                 mass_kg: float = 8.5,
                 volume_m3: float = 0.0086,  # slightly positive buoyancy
                 length_m: float = 0.80,     # 2026 V1.6 <=800mm bonus compliant
                 diameter_m: float = 0.15,   # 2026 V1.6 <=150mm bonus compliant
                 water_density_kg_m3: float = 1025.0,
                 counter_rotating_prop: bool = True):
        self.m = mass_kg
        self.vol = volume_m3
        self.rho = water_density_kg_m3
        self.g = 9.80665
        self.w = self.m * self.g
        self.b = self.rho * self.vol * self.g
        self.L = length_m
        self.D = diameter_m
        self.counter_rotating_prop = counter_rotating_prop

        # Center of Gravity (CG) and Center of Buoyancy (CB) in body coordinates (meters)
        # For hydrostatic stability, CB is positioned above CG: z_g > z_b (NED z positive down)
        self.r_g = np.array([0.0, 0.0, 0.015], dtype=np.float64)   # 15mm below origin
        self.r_b = np.array([0.0, 0.0, -0.010], dtype=np.float64)  # 10mm above origin

        # Rigid body moments of inertia (approx cylinder / prolate spheroid)
        I_xx = 0.5 * self.m * ((self.D / 2.0) ** 2)
        I_yy = (1.0 / 12.0) * self.m * (3.0 * ((self.D / 2.0) ** 2) + self.L ** 2)
        I_zz = I_yy
        self.I_diag = np.array([I_xx, I_yy, I_zz], dtype=np.float64)
        self.I_b = np.diag(self.I_diag)

        # 1. Rigid-Body Mass Matrix M_RB
        self.M_rb = np.diag([self.m, self.m, self.m, I_xx, I_yy, I_zz])

        # 2. Added Mass Matrix M_A (hydrodynamic virtual mass of displaced water)
        # Slender body approximations for prolate spheroid (Fossen 2011)
        self.X_udot = -0.05 * self.m  # Surge added mass (~5% of dry mass)
        self.Y_vdot = -0.85 * self.m  # Sway added mass (~85% of dry mass)
        self.Z_wdot = -0.85 * self.m  # Heave added mass
        self.K_pdot = -0.05 * I_xx    # Roll added inertia
        self.M_qdot = -0.70 * I_yy    # Pitch added inertia
        self.N_rdot = -0.70 * I_zz    # Yaw added inertia

        self.M_a = -np.diag([
            self.X_udot, self.Y_vdot, self.Z_wdot,
            self.K_pdot, self.M_qdot, self.N_rdot
        ])
        self.M_total = self.M_rb + self.M_a
        self.M_inv = np.linalg.inv(self.M_total)

        # 3. Damping Coefficients (Linear and Quadratic Drag)
        self.D_lin = np.diag([4.0, 28.0, 28.0, 0.15, 4.5, 4.5])
        self.D_quad = np.diag([12.0, 65.0, 65.0, 0.35, 18.0, 18.0])

        # Fin geometry parameters
        self.fin_area = 0.0035  # m^2 per fin
        self.fin_arm_x = 0.42 * self.L  # aft of CG
        self.fin_arm_r = 0.5 * self.D + 0.025  # radial roll moment arm

        # State Vectors:
        # eta = [x, y, z, phi (roll), theta (pitch), psi (yaw)] in NED earth frame
        self.eta = np.zeros(6, dtype=np.float64)
        # nu = [u (surge), v (sway), w (heave), p (roll rate), q (pitch rate), r (yaw rate)] in body frame
        self.nu = np.zeros(6, dtype=np.float64)

    def coriolis_matrix(self, nu: np.ndarray, nu_r: np.ndarray) -> np.ndarray:
        """
        Computes total Coriolis-centripetal matrix C(nu, nu_r) = C_RB(nu) + C_A(nu_r)
        using Fossen (2011) skew-symmetric parameterization.
        """
        v1 = nu[0:3]
        v2 = nu[3:6]

        # Rigid-body Coriolis C_RB(nu)
        C_rb = np.zeros((6, 6), dtype=np.float64)
        C_rb[0:3, 3:6] = -self.m * _skew(v1)
        C_rb[3:6, 0:3] = -self.m * _skew(v1)
        C_rb[3:6, 3:6] = -_skew(self.I_b @ v2)

        # Added-mass Coriolis C_A(nu_r) for diagonal M_A
        a1 = self.M_a[0:3, 0:3] @ nu_r[0:3]
        a2 = self.M_a[3:6, 3:6] @ nu_r[3:6]
        C_a = np.zeros((6, 6), dtype=np.float64)
        C_a[0:3, 3:6] = -_skew(a1)
        C_a[3:6, 0:3] = -_skew(a1)
        C_a[3:6, 3:6] = -_skew(a2)

        return C_rb + C_a

    def restoring_forces(self, eta: Optional[np.ndarray] = None) -> np.ndarray:
        """Computes hydrostatic restoring wrench g(eta) due to gravity and buoyancy."""
        e = self.eta if eta is None else eta
        phi = e[3]
        theta = e[4]

        sin_phi = math.sin(phi)
        cos_phi = math.cos(phi)
        sin_theta = math.sin(theta)
        cos_theta = math.cos(theta)

        # Net forces in body frame
        f_g = np.array([
            (self.w - self.b) * sin_theta,
            -(self.w - self.b) * cos_theta * sin_phi,
            -(self.w - self.b) * cos_theta * cos_phi
        ], dtype=np.float64)

        # Net moments in body frame: r_g x W - r_b x B
        m_g = np.array([
            (self.r_g[1] * self.w - self.r_b[1] * self.b) * cos_theta * cos_phi
            - (self.r_g[2] * self.w - self.r_b[2] * self.b) * cos_theta * sin_phi,
            -(self.r_g[0] * self.w - self.r_b[0] * self.b) * cos_theta * cos_phi
            - (self.r_g[2] * self.w - self.r_b[2] * self.b) * sin_theta,
            (self.r_g[0] * self.w - self.r_b[0] * self.b) * cos_theta * sin_phi
            + (self.r_g[1] * self.w - self.r_b[1] * self.b) * sin_theta
        ], dtype=np.float64)

        return np.concatenate([-f_g, -m_g])

    def rotation_matrix(self, eta: Optional[np.ndarray] = None) -> np.ndarray:
        """Euler angle transformation from Body frame to NED Earth frame."""
        e = self.eta if eta is None else eta
        phi, theta, psi = e[3], e[4], e[5]

        c_p = math.cos(phi);   s_p = math.sin(phi)
        c_t = math.cos(theta); s_t = math.sin(theta)
        c_s = math.cos(psi);   s_s = math.sin(psi)

        return np.array([
            [c_s * c_t, c_s * s_t * s_p - s_s * c_p, c_s * s_t * c_p + s_s * s_p],
            [s_s * c_t, s_s * s_t * s_p + c_s * c_p, s_s * s_t * c_p - c_s * s_p],
            [-s_t,      c_t * s_p,                   c_t * c_p]
        ], dtype=np.float64)

    def angular_rate_matrix(self, eta: Optional[np.ndarray] = None) -> np.ndarray:
        """Transforms body angular velocity [p, q, r] to Euler rate [phi_dot, theta_dot, psi_dot]."""
        e = self.eta if eta is None else eta
        phi, theta = e[3], e[4]

        s_p = math.sin(phi);   c_p = math.cos(phi)
        c_t = math.cos(theta)
        if abs(c_t) < 1e-4:
            c_t = math.copysign(1e-4, c_t)
        t_t = math.sin(theta) / c_t

        return np.array([
            [1.0, s_p * t_t, c_p * t_t],
            [0.0, c_p,       -s_p],
            [0.0, s_p / c_t, c_p / c_t]
        ], dtype=np.float64)

    @staticmethod
    def _fin_cl(delta_rad: float, lift_slope: float = 3.8) -> float:
        """Nonlinear hydrofoil lift coefficient with smooth stall saturation past +-15 deg."""
        stall_rad = math.radians(15.0)
        if abs(delta_rad) <= stall_rad:
            return lift_slope * delta_rad
        cl_max = lift_slope * stall_rad
        excess = abs(delta_rad) - stall_rad
        cl_post = max(0.35 * cl_max, cl_max * math.exp(-2.2 * excess))
        return math.copysign(cl_post, delta_rad)

    def compute_actuator_wrench(self,
                                thrust_n: float,
                                fin_angles_deg: np.ndarray,
                                nu_r: Optional[np.ndarray] = None) -> np.ndarray:
        """
        Computes 6-DoF input wrench tau from:
        - Propeller thrust along x-axis (body surge) and optional reaction torque
        - 4x Fin control surfaces (X-Rudder layout at 45 deg) with stall saturation
        """
        v_rel = self.nu if nu_r is None else nu_r
        tau = np.zeros(6, dtype=np.float64)
        tau[0] = thrust_n  # Surge force

        # Single-propeller reaction roll torque if not counter-rotating
        if not self.counter_rotating_prop and thrust_n > 0.0:
            tau[3] -= 0.012 * thrust_n

        # Hydrodynamic lift from fins proportional to dynamic pressure q = 0.5 * rho * u^2
        u = max(0.2, float(v_rel[0]))  # forward relative speed
        q_dyn = 0.5 * self.rho * (u ** 2)

        # Fin angles in radians: delta1 (TL), delta2 (TR), delta3 (BL), delta4 (BR)
        deltas = np.radians(np.clip(fin_angles_deg, -30.0, 30.0))
        cl_vals = np.array([self._fin_cl(float(d)) for d in deltas], dtype=np.float64)
        fin_lifts = q_dyn * self.fin_area * cl_vals

        # Induced drag penalty from fin deflections
        fin_drag = np.sum(q_dyn * self.fin_area * (0.015 + 0.12 * (cl_vals ** 2)))
        tau[0] -= fin_drag

        # X-Rudder moment coupling (matches ControlAllocator matrix):
        # Fin 1 (Top-Left):     Pitch Up (+), Yaw Left (-),  Roll CW (+)
        # Fin 2 (Top-Right):    Pitch Up (+), Yaw Right (+), Roll CCW (-)
        # Fin 3 (Bottom-Left):  Pitch Down (-), Yaw Left (-), Roll CCW (-)
        # Fin 4 (Bottom-Right): Pitch Down (-), Yaw Right (+), Roll CW (+)
        inv_sqrt2 = 0.70710678

        m_pitch = self.fin_arm_x * inv_sqrt2 * (fin_lifts[0] + fin_lifts[1] - fin_lifts[2] - fin_lifts[3])
        m_yaw   = self.fin_arm_x * inv_sqrt2 * (-fin_lifts[0] + fin_lifts[1] - fin_lifts[2] + fin_lifts[3])
        m_roll  = self.fin_arm_r * (fin_lifts[0] - fin_lifts[1] - fin_lifts[2] + fin_lifts[3])

        tau[3] += m_roll
        tau[4] += m_pitch
        tau[5] += m_yaw
        return tau

    def _state_derivatives(self,
                           eta: np.ndarray,
                           nu: np.ndarray,
                           thrust_n: float,
                           fin_angles_deg: np.ndarray,
                           current_ned: Optional[np.ndarray] = None):
        """Evaluates (eta_dot, nu_dot) at state (eta, nu)."""
        R = self.rotation_matrix(eta)
        T = self.angular_rate_matrix(eta)

        # Relative velocity accounting for ocean/pool current in NED frame
        if current_ned is not None:
            v_c_body = R.T @ np.asarray(current_ned, dtype=np.float64)
            nu_r = nu.copy()
            nu_r[0:3] = nu[0:3] - v_c_body
        else:
            nu_r = nu

        tau = self.compute_actuator_wrench(thrust_n, fin_angles_deg, nu_r=nu_r)
        coriolis_wrench = self.coriolis_matrix(nu, nu_r) @ nu_r
        damping_wrench = self.D_lin @ nu_r + self.D_quad @ (np.abs(nu_r) * nu_r)
        restoring = self.restoring_forces(eta)

        net_wrench = tau - coriolis_wrench - damping_wrench - restoring
        nu_dot = self.M_inv @ net_wrench

        pos_dot = R @ nu[0:3]
        euler_dot = T @ nu[3:6]
        eta_dot = np.concatenate([pos_dot, euler_dot])
        return eta_dot, nu_dot

    def step(self,
             dt: float,
             thrust_n: float,
             fin_angles_deg: np.ndarray,
             current_ned: Optional[np.ndarray] = None):
        """Advances the 6-DoF state by dt seconds using 4th-order Runge-Kutta (RK4) integration."""
        if dt <= 0.0:
            return

        eta0 = self.eta
        nu0 = self.nu

        k1_eta, k1_nu = self._state_derivatives(eta0, nu0, thrust_n, fin_angles_deg, current_ned)
        k2_eta, k2_nu = self._state_derivatives(
            eta0 + 0.5 * dt * k1_eta, nu0 + 0.5 * dt * k1_nu, thrust_n, fin_angles_deg, current_ned
        )
        k3_eta, k3_nu = self._state_derivatives(
            eta0 + 0.5 * dt * k2_eta, nu0 + 0.5 * dt * k2_nu, thrust_n, fin_angles_deg, current_ned
        )
        k4_eta, k4_nu = self._state_derivatives(
            eta0 + dt * k3_eta, nu0 + dt * k3_nu, thrust_n, fin_angles_deg, current_ned
        )

        self.eta = eta0 + (dt / 6.0) * (k1_eta + 2.0 * k2_eta + 2.0 * k3_eta + k4_eta)
        self.nu = nu0 + (dt / 6.0) * (k1_nu + 2.0 * k2_nu + 2.0 * k3_nu + k4_nu)

        # Boundary condition at water surface (z <= 0)
        if self.eta[2] < 0.0:
            self.eta[2] = 0.0
            if self.nu[2] < 0.0:
                self.nu[2] = 0.0

        # Normalize Euler angles to [-pi, pi]
        self.eta[3] = (self.eta[3] + math.pi) % (2.0 * math.pi) - math.pi
        self.eta[4] = (self.eta[4] + math.pi) % (2.0 * math.pi) - math.pi
        self.eta[5] = (self.eta[5] + math.pi) % (2.0 * math.pi) - math.pi

    def get_telemetry(self) -> Dict[str, Any]:
        return {
            "x_m": round(float(self.eta[0]), 2),
            "y_m": round(float(self.eta[1]), 2),
            "depth_m": round(float(self.eta[2]), 3),
            "roll_deg": round(math.degrees(float(self.eta[3])), 2),
            "pitch_deg": round(math.degrees(float(self.eta[4])), 2),
            "yaw_deg": round(math.degrees(float(self.eta[5])), 2),
            "u_surge_m_s": round(float(self.nu[0]), 2),
            "v_sway_m_s": round(float(self.nu[1]), 2),
            "w_heave_m_s": round(float(self.nu[2]), 2),
            "p_roll_rate_deg_s": round(math.degrees(float(self.nu[3])), 2),
            "q_pitch_rate_deg_s": round(math.degrees(float(self.nu[4])), 2),
            "r_yaw_rate_deg_s": round(math.degrees(float(self.nu[5])), 2)
        }


if __name__ == "__main__":
    sim = SixDoFUnderwaterRocket()
    print("=== 6-DOF NONLINEAR UNDERWATER DYNAMICS SIMULATION (RK4 + CORIOLIS) ===")
    print("Simulating 5 seconds of powered forward flight with pitch-up command...")
    dt = 0.02
    sim.eta[2] = 1.5  # start at 1.5m depth
    for t in range(250):  # 5.0 seconds
        thrust = 28.0  # Newtons
        # Pitch-up fin angles on X-rudder
        fins = np.array([10.0, 10.0, -10.0, -10.0])
        sim.step(dt, thrust, fins)
        if t % 50 == 0:
            telem = sim.get_telemetry()
            print(
                f"t={t*dt:.1f}s | X={telem['x_m']}m, Depth={telem['depth_m']}m, "
                f"Pitch={telem['pitch_deg']}°, Surge={telem['u_surge_m_s']}m/s"
            )
