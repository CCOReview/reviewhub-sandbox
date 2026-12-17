import unittest

from examples.dispatch import carton_count, dispatch_fee


class DispatchTest(unittest.TestCase):
    def test_even_load(self):
        self.assertEqual(carton_count(12, 6), 2)
        self.assertEqual(dispatch_fee(2), 6)

    def test_payment(self):
        from examples.dispatch import amount_due

        self.assertEqual(amount_due(4, 3), 9)
