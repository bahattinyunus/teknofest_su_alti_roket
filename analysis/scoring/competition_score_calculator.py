"""
TEKNOFEST 2026 Su Alti Roket Yarismasi (V1.6) Competition Score & Compliance Calculator
Models the official 2026 V1.6 scoring breakdown, qualification thresholds, and dimension bonuses:
- Reports & Technical Evaluation: max 270 pts
- Dimension Bonus: max 30 pts (Length <= 800mm: +15, Diameter <= 150mm: +15)
- Stage 1 (Autonomous Cruise 50m & Return + Recovery): max 300 pts (Qualification threshold: 150 pts)
- Stage 2 (30m Cruise, Yunuslama > +30 deg, Hatch, Rocket Launch): max 400 pts + <80 pts time bonus
  (Award ranking minimum threshold: 300 pts)
"""

from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class VehicleDimensionsMM:
    length_mm: float = 800.0
    diameter_mm: float = 150.0
    fin_envelope_width_mm: float = 280.0
    fin_envelope_height_mm: float = 280.0


class Teknofest2026ScoreCalculator:
    MAX_LENGTH_MM = 1000.0
    MAX_DIAMETER_MM = 200.0
    MAX_ENVELOPE_XY_MM = 350.0
    BONUS_LENGTH_MM = 800.0
    BONUS_DIAMETER_MM = 150.0

    STAGE1_PASS_THRESHOLD = 150.0
    STAGE2_AWARD_THRESHOLD = 300.0

    def evaluate_dimensions(self, dims: VehicleDimensionsMM) -> Dict[str, Any]:
        violations: List[str] = []
        if dims.length_mm > self.MAX_LENGTH_MM:
            violations.append(f"Length {dims.length_mm}mm exceeds 1000mm max limit")
        if dims.diameter_mm > self.MAX_DIAMETER_MM:
            violations.append(f"Diameter {dims.diameter_mm}mm exceeds 200mm max limit")
        if dims.fin_envelope_width_mm > self.MAX_ENVELOPE_XY_MM or dims.fin_envelope_height_mm > self.MAX_ENVELOPE_XY_MM:
            violations.append("Fin envelope exceeds 350x350mm surface bounding box")

        bonus_length = 15.0 if (not violations and dims.length_mm <= self.BONUS_LENGTH_MM) else 0.0
        bonus_diameter = 15.0 if (not violations and dims.diameter_mm <= self.BONUS_DIAMETER_MM) else 0.0

        return {
            "compliant": len(violations) == 0,
            "violations": violations,
            "length_bonus_pts": bonus_length,
            "diameter_bonus_pts": bonus_diameter,
            "total_dimension_bonus_pts": bonus_length + bonus_diameter,
        }

    def compute_total_score(self,
                            dims: VehicleDimensionsMM,
                            report_score: float = 240.0,
                            stage1_score: float = 300.0,
                            stage2_base_score: float = 400.0,
                            stage2_completion_time_s: float = 25.0,
                            stage2_max_time_s: float = 60.0) -> Dict[str, Any]:
        dim_eval = self.evaluate_dimensions(dims)
        rep = max(0.0, min(270.0, report_score))
        s1 = max(0.0, min(300.0, stage1_score))
        s2_base = max(0.0, min(400.0, stage2_base_score))

        # Stage-1 qualification gate (must score >= 150 pts to attempt Stage-2)
        stage1_qualified = s1 >= self.STAGE1_PASS_THRESHOLD

        # Time bonus (< 80 pts) scales linearly with remaining time out of 60s when Stage-2 succeeds
        if stage1_qualified and s2_base >= self.STAGE2_AWARD_THRESHOLD and 0.0 < stage2_completion_time_s < stage2_max_time_s:
            remaining_ratio = (stage2_max_time_s - stage2_completion_time_s) / stage2_max_time_s
            s2_time_bonus = round(min(79.9, remaining_ratio * 80.0), 2)
        else:
            s2_time_bonus = 0.0

        effective_s2 = (s2_base + s2_time_bonus) if stage1_qualified else 0.0
        award_eligible = dim_eval["compliant"] and stage1_qualified and (s2_base >= self.STAGE2_AWARD_THRESHOLD)

        total = rep + dim_eval["total_dimension_bonus_pts"] + s1 + effective_s2

        return {
            "dimension_compliant": dim_eval["compliant"],
            "dimension_violations": dim_eval["violations"],
            "dimension_bonus_pts": dim_eval["total_dimension_bonus_pts"],
            "report_score_pts": round(rep, 2),
            "stage1_score_pts": round(s1, 2),
            "stage1_qualified_for_stage2": stage1_qualified,
            "stage2_base_pts": round(s2_base if stage1_qualified else 0.0, 2),
            "stage2_time_bonus_pts": s2_time_bonus,
            "total_score_pts": round(total, 2),
            "award_ranking_eligible": award_eligible,
        }


if __name__ == "__main__":
    calc = Teknofest2026ScoreCalculator()
    compact_vehicle = VehicleDimensionsMM(length_mm=780.0, diameter_mm=145.0)
    res = calc.compute_total_score(
        dims=compact_vehicle,
        report_score=245.0,
        stage1_score=300.0,
        stage2_base_score=400.0,
        stage2_completion_time_s=24.0,
    )
    print("=== TEKNOFEST 2026 V1.6 SCORE ESTIMATE ===")
    for k, v in res.items():
        print(f"  {k}: {v}")
