import unittest
from examples.receipts import receipts_for


class ReceiptTest(unittest.TestCase):
    def test_paid_purchase(self):
        row = {"account": "sample", "paid": True, "amount": 24}
        self.assertEqual(receipts_for([row], "sample"), [row])
