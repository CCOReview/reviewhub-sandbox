import unittest

from examples.conversions import miles


class ConversionTests(unittest.TestCase):
    def test_mile(self):
        self.assertAlmostEqual(miles(1.609344), 1)

    def test_meter_reading(self):
        from examples.conversions import meters_to_kilometers

        self.assertEqual(meters_to_kilometers(3000), 3)
        self.assertEqual(meters_to_kilometers(0), 0)
