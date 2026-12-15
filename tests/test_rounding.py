import unittest

from duration import started_minutes


class RoundingTest(unittest.TestCase):
    def test_partial_minutes(self):
        for seconds, expected in [(1, 1), (59, 1), (61, 2), (119, 2)]:
            with self.subTest(seconds=seconds):
                self.assertEqual(started_minutes(seconds), expected)
