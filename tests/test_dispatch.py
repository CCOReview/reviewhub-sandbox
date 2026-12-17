import unittest

from examples.dispatch import carton_count, dispatch_fee


class DispatchTest(unittest.TestCase):
    def test_even_load(self):
        self.assertEqual(carton_count(12, 6), 2)
        self.assertEqual(dispatch_fee(2), 6)

    def test_partly_filled_carton(self):
        from examples.dispatch import remaining_spaces

        self.assertEqual(remaining_spaces(8, 6), 4)
