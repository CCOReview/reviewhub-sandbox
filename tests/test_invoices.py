import unittest
from examples.invoices import export_invoices


class InvoiceTests(unittest.TestCase):
    def test_paid_invoice(self):
        paid = {"customer": "north", "paid": True, "total": 5}
        self.assertEqual(export_invoices([paid], "north"), [paid])
