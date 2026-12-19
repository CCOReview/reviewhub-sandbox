import unittest
from display_hours import elapsed_hours
from display_seconds import seconds_field


class ElapsedFields(unittest.TestCase):
    def test_fields(self):
        self.assertEqual(elapsed_hours(3661), 1)
        self.assertEqual(seconds_field(3661), 1)
