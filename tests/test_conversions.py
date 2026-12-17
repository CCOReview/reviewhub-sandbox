import unittest

from examples.conversions import miles


class ConversionTests(unittest.TestCase):
    def test_mile(self):
        self.assertAlmostEqual(miles(1.609344), 1)
