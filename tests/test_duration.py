import unittest

from duration import format_duration


class DurationTest(unittest.TestCase):
    def test_boundaries(self):
        for seconds, display in [
            (0, "00:00:00"),
            (59, "00:00:59"),
            (60, "00:01:00"),
            (3599, "00:59:59"),
            (3600, "01:00:00"),
            (3661, "01:01:01"),
            (360000, "100:00:00"),
        ]:
            with self.subTest(seconds=seconds):
                self.assertEqual(format_duration(seconds), display)

    def test_negative(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

    def test_non_integers(self):
        for value in [False, True, "1", 1.5, None]:
            with self.subTest(value=value), self.assertRaises(TypeError):
                format_duration(value)
