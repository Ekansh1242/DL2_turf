"""Regression tests for the campus booking clock."""
import unittest
from datetime import datetime, timedelta, timezone

from app.core.timezone import to_local_naive


class CampusTimeTests(unittest.TestCase):
    def test_local_input_is_preserved(self):
        local = datetime(2026, 3, 1, 8, 30)
        self.assertEqual(to_local_naive(local), local)

    def test_last_second_before_ist_midnight(self):
        instant = datetime(2026, 12, 31, 18, 29, 59, tzinfo=timezone.utc)
        self.assertEqual(to_local_naive(instant), datetime(2026, 12, 31, 23, 59, 59))

    def test_ist_midnight_starts_new_year(self):
        instant = datetime(2026, 12, 31, 18, 30, tzinfo=timezone.utc)
        self.assertEqual(to_local_naive(instant), datetime(2027, 1, 1))

    def test_offset_conversion_can_move_booking_to_previous_day(self):
        instant = datetime(2026, 4, 1, 1, tzinfo=timezone(timedelta(hours=9)))
        self.assertEqual(to_local_naive(instant), datetime(2026, 3, 31, 21, 30))
