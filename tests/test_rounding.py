import unittest

from duration import started_minutes


class RoundingTest(unittest.TestCase):
    def test_partial_minutes(self):
        for seconds, expected in [(1, 1), (59, 1), (61, 2), (119, 2)]:
            with self.subTest(seconds=seconds):
                self.assertEqual(started_minutes(seconds), expected)

    def test_exact_boundaries(self):
        for seconds, expected in [(0, 0), (60, 1), (120, 2), (60 * 10**18, 10**18)]:
            with self.subTest(seconds=seconds):
                self.assertEqual(started_minutes(seconds), expected)
