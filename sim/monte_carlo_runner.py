"""
Monte Carlo 6-DoF Robustness & Sensitivity Verification Suite
Perturbs ocean/pool currents, propulsion thrust sag (battery discharge),
and optional single-fin failures across N randomized trials to quantify
mission reliability for TEKNOFEST KTR / Final engineering reports.
"""

import os
import sys
import random
from typing import Dict, Any, List, Optional

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from sim.closed_loop_6dof_sim import ClosedLoop6DoFMissionSimulator


def run_monte_carlo(mode: int = 2,
                    num_trials: int = 12,
                    max_current_m_s: float = 0.25,
                    thrust_variation_pct: float = 12.0,
                    fault_probability: float = 0.25,
                    seed: Optional[int] = 42,
                    dt: float = 0.02) -> Dict[str, Any]:
    rng = random.Random(seed)
    trials: List[Dict[str, Any]] = []

    nominal_thrust = 65.0
    max_duration = 95.0 if mode == 1 else 55.0

    for i in range(num_trials):
        cx = rng.uniform(-max_current_m_s * 0.5, max_current_m_s * 0.5)
        cy = rng.uniform(-max_current_m_s, max_current_m_s)
        thrust_scale = 1.0 + rng.uniform(-thrust_variation_pct / 100.0, thrust_variation_pct / 100.0)
        thrust_n = nominal_thrust * thrust_scale
        disabled_fin = rng.randint(0, 3) if rng.random() < fault_probability else None

        sim = ClosedLoop6DoFMissionSimulator(
            mode=mode,
            current_ned=(cx, cy, 0.0),
            disabled_fin_index=disabled_fin,
            cruise_thrust_n=thrust_n,
        )
        res = sim.run(max_duration_s=max_duration, dt=dt)
        trials.append({
            "trial": i + 1,
            "current_ned": (round(cx, 3), round(cy, 3), 0.0),
            "thrust_n": round(thrust_n, 1),
            "disabled_fin": disabled_fin,
            "completed": res["completed"],
            "rocket_fired": res["rocket_fired"],
            "elapsed_s": res["elapsed_s"],
            "max_cross_track_m": res["max_cross_track_m"],
            "final_stage": res["final_stage"],
        })

    successes = [t for t in trials if t["completed"]]
    success_rate_pct = (len(successes) / max(1, num_trials)) * 100.0
    avg_time_s = sum(t["elapsed_s"] for t in successes) / len(successes) if successes else 0.0
    max_y_err = max((t["max_cross_track_m"] for t in trials), default=0.0)
    fault_trials = [t for t in trials if t["disabled_fin"] is not None]
    fault_success_rate = (
        (sum(1 for t in fault_trials if t["completed"]) / len(fault_trials)) * 100.0
        if fault_trials else 100.0
    )

    return {
        "mode": mode,
        "num_trials": num_trials,
        "success_count": len(successes),
        "success_rate_pct": round(success_rate_pct, 1),
        "fault_injected_trials": len(fault_trials),
        "fault_survival_rate_pct": round(fault_success_rate, 1),
        "mean_completion_time_s": round(avg_time_s, 2),
        "worst_cross_track_error_m": round(max_y_err, 2),
        "trials": trials,
    }


if __name__ == "__main__":
    print("=== TEKNOFEST 2026 MONTE CARLO 6-DoF ROBUSTNESS SUITE ===")
    for m in (1, 2):
        summary = run_monte_carlo(mode=m, num_trials=8, seed=2026)
        print(
            f"Stage {m} | Success: {summary['success_count']}/{summary['num_trials']} "
            f"({summary['success_rate_pct']}%) | Fault Survival: {summary['fault_survival_rate_pct']}% | "
            f"Mean Time: {summary['mean_completion_time_s']}s | Worst Y-Err: {summary['worst_cross_track_error_m']}m"
        )
