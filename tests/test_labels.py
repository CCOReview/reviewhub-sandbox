import unittest

from duration import duration_labels
from labels import next_label


class LabelTest(unittest.TestCase):
    def test_format_in_order(self):
        self.assertEqual(duration_labels([]), [])
        self.assertEqual(duration_labels([60, 0]), ["00:01:00", "00:00:00"])

    def test_step_forward(self):
        self.assertEqual(next_label(["first", "last"], 0), "last")
        self.assertIsNone(next_label(["first"], -1))

    def test_end_of_sequence(self):
        self.assertIsNone(next_label([], 0))
        self.assertIsNone(next_label(["only"], 0))
        self.assertIsNone(next_label(["first", "last"], 1))
        self.assertIsNone(next_label(["first", "last"], 2))
