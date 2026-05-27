from __future__ import annotations

import unittest

from fractional_visualizer_core import (
    MM_PER_INCH,
    THREADS,
    fraction_for,
    nearest_drill,
    nearest_drills,
    parse_measurement,
    tap_drill_value,
)


class FractionalVisualizerCoreTests(unittest.TestCase):
    def test_parse_fraction_decimal_and_metric_inputs(self) -> None:
        self.assertAlmostEqual(parse_measurement("7/16"), 0.4375)
        self.assertAlmostEqual(parse_measurement("1 3/8"), 1.375)
        self.assertAlmostEqual(parse_measurement("0.4375"), 0.4375)
        self.assertAlmostEqual(parse_measurement("11.1125mm"), 0.4375, places=6)

    def test_fraction_rounding_modes(self) -> None:
        self.assertEqual(fraction_for(0.4375, 64).label, '7/16"')
        self.assertEqual(fraction_for(0.438, 64, "down").label, '7/16"')
        self.assertEqual(fraction_for(0.438, 64, "up").label, '29/64"')

    def test_nearest_drill_match(self) -> None:
        match = nearest_drill(0.4375)
        self.assertEqual(match.label, '7/16"')
        self.assertEqual(match.kind, "fractional")
        self.assertAlmostEqual(match.error, 0.0)
        self.assertEqual(len(nearest_drills(0.4375)), 8)

    def test_tap_drill_helper(self) -> None:
        quarter_twenty = next(thread for thread in THREADS if thread.label == "1/4-20 UNC")
        tap = tap_drill_value(quarter_twenty)
        self.assertAlmostEqual(tap.drill, 0.2)
        self.assertEqual(tap.pitch_label, "20 TPI")

        m6 = next(thread for thread in THREADS if thread.label == "M6 x 1.00")
        metric_tap = tap_drill_value(m6)
        self.assertAlmostEqual(metric_tap.drill * MM_PER_INCH, 5.0)


if __name__ == "__main__":
    unittest.main()
