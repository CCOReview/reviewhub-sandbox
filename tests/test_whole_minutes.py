import unittest

from duration import whole_minutes


class WholeMinuteTests(unittest.TestCase):
    def test_rounds_down(self):
        for seconds, minutes in [(0, 0), (59, 0), (60, 1), (119, 1), (120, 2)]:
            with self.subTest(seconds=seconds):
                self.assertEqual(whole_minutes(seconds), minutes)

    def test_rejects_invalid_input(self):
        with self.assertRaises(TypeError):
            whole_minutes(True)
        with self.assertRaises(ValueError):
            whole_minutes(-1)
