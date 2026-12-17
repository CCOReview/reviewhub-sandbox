import unittest

from examples.conversions import miles


class ConversionTests(unittest.TestCase):
    def test_mile(self):
        self.assertAlmostEqual(miles(1.609344), 1)

    def test_zero_label(self):
        from examples.conversions import distance_label

        self.assertEqual(distance_label(0), "0.0 mi")
