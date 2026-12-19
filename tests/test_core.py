import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import math
import unittest
from concrete_batch_takeoff import estimate_job, zone_volume_ft3


def zone(**kw):
    base = dict(job_id="J1", zone_id="Z1", shape="rectangle", operation="add", length_ft="20", width_ft="10", thickness_in="4", quantity="1")
    base.update(kw)
    return base


class TakeoffTests(unittest.TestCase):
    def test_documented_slab_example(self):
        r = estimate_job([zone()])
        self.assertAlmostEqual(r["raw_volume_ft3"], 200 / 3)
        self.assertAlmostEqual(r["estimated_volume_ft3"], 73.3333333333)
        self.assertEqual(r["order_yd3"], 2.75)
        self.assertEqual(r["bags"], 123)
        self.assertAlmostEqual(r["placed_weight_lb"], 11000)

    def test_circle_and_cutout(self):
        circle = zone(shape="circle", diameter_ft="10")
        self.assertAlmostEqual(zone_volume_ft3(circle), math.pi * 25 / 3)
        rows = [zone(), zone(zone_id="Z2", length_ft="2", width_ft="2", operation="subtract")]
        self.assertAlmostEqual(estimate_job(rows)["raw_volume_ft3"], 65.3333333333)

    def test_rejects_nonpositive_net_volume(self):
        with self.assertRaises(ValueError):
            estimate_job([zone(operation="subtract")])


if __name__ == "__main__":
    unittest.main()
