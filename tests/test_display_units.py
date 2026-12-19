import unittest

from display_units import minutes_to_seconds


class PreviewConversionTest(unittest.TestCase):
    def test_whole_minutes(self):
        self.assertEqual(minutes_to_seconds(0), 0)
        self.assertEqual(minutes_to_seconds(1), 60)
        self.assertEqual(minutes_to_seconds(2), 120)
