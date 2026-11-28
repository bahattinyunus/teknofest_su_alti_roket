import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analysis.hydrostatics.buoyancy_and_trim import HydrostaticsTrimAnalyzer


class TestHydrostaticsAndTrim(unittest.TestCase):
    def test_default_seawater_stability_and_positive_buoyancy(self):
        an = HydrostaticsTrimAnalyzer.default_2026_vehicle(water_density_kg_m3=1025.0)
        res = an.analyze(include_expendable_payload=True)
        self.assertTrue(res["hydrostatically_stable"])
        self.assertTrue(res["positive_recovery_compliant"])
        self.assertGreater(res["bg_vertical_mm"], 15.0)
        self.assertGreater(res["net_buoyancy_n"], 0.5)

    def test_post_launch_buoyancy_increases_after_rocket_fires(self):
        an = HydrostaticsTrimAnalyzer.default_2026_vehicle(water_density_kg_m3=1025.0)
        pre = an.analyze(include_expendable_payload=True)
        post = an.analyze(include_expendable_payload=False)
        self.assertGreater(post["net_buoyancy_n"], pre["net_buoyancy_n"])
        self.assertLess(post["total_mass_kg"], pre["total_mass_kg"])

    def test_freshwater_vs_seawater_buoyancy_difference(self):
        sea = HydrostaticsTrimAnalyzer.default_2026_vehicle(1025.0).analyze()
        pool = HydrostaticsTrimAnalyzer.default_2026_vehicle(1000.0).analyze()
        self.assertGreater(sea["buoyancy_n"], pool["buoyancy_n"])


if __name__ == "__main__":
    unittest.main()
