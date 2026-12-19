import unittest

from duration import format_duration


class DurationRolloverTest(unittest.TestCase):
    def test_day_boundary(self):
        self.assertEqual(format_duration(86399), "23:59:59")
        self.assertEqual(format_duration(86400), "24:00:00")
        self.assertEqual(format_duration(86401), "24:00:01")
