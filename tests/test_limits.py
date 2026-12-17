import unittest
from examples.limits import accepts_batch, next_batch_id


class LimitsTest(unittest.TestCase):
    def test_small_batch(self):
        self.assertTrue(accepts_batch(1, 5))
        self.assertEqual(next_batch_id([1, 2]), 3)
