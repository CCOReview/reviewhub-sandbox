import unittest

from examples.dispatch import carton_count, dispatch_fee, remaining_spaces


class DispatchTest(unittest.TestCase):
    def test_even_load(self):
        self.assertEqual(carton_count(12, 6), 2)
        self.assertEqual(dispatch_fee(2), 6)

    def test_partly_filled_carton(self):
        self.assertEqual(remaining_spaces(8, 6), 4)

    def test_empty_and_full_cartons(self):
        self.assertEqual(remaining_spaces(0, 6), 0)
        self.assertEqual(remaining_spaces(12, 6), 0)
