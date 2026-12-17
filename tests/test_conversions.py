import unittest

from examples.conversions import miles


class ConversionTests(unittest.TestCase):
    def test_mile(self):
        self.assertAlmostEqual(miles(1.609344), 1)

    def test_whole_kilometers(self):
        from examples.conversions import kilometers

        self.assertEqual(kilometers(3000), 3)
