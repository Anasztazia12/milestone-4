from datetime import datetime
from unittest.mock import patch

from django.test import TestCase
from django.utils import timezone

from .forms import OrderForm


class OpeningHoursTests(TestCase):
    def order_is_valid(self, ordered_at, collect_at):
        now = timezone.make_aware(datetime.fromisoformat(ordered_at))
        with patch('django.utils.timezone.now', return_value=now):
            form = OrderForm(data={
                'full_name': 'Diner One',
                'phone_number': '07123456789',
                'collection_time': collect_at,
            })
            return form.is_valid()

    def test_collection_at_3am_is_invalid(self):
        self.assertFalse(
            self.order_is_valid('2027-01-11T15:00', '2027-01-12T03:00')
        )

    def test_tuesday_closes_at_9pm(self):
        self.assertTrue(
            self.order_is_valid('2027-01-11T15:00', '2027-01-12T20:30')
        )
        self.assertFalse(
            self.order_is_valid('2027-01-11T15:00', '2027-01-12T21:30')
        )

    def test_friday_and_saturday_close_at_11pm(self):
        self.assertTrue(
            self.order_is_valid('2027-01-11T15:00', '2027-01-15T22:30')
        )
        self.assertTrue(
            self.order_is_valid('2027-01-11T15:00', '2027-01-16T22:30')
        )

    def test_same_day_orders_start_half_an_hour_before_opening(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T11:15', '2027-01-12T13:00')
        )
        self.assertTrue(
            self.order_is_valid('2027-01-12T11:30', '2027-01-12T13:00')
        )

    def test_same_day_orders_stop_one_hour_before_closing(self):
        self.assertTrue(
            self.order_is_valid('2027-01-12T19:45', '2027-01-12T20:30')
        )
        self.assertFalse(
            self.order_is_valid('2027-01-12T20:00', '2027-01-12T20:45')
        )

    def test_order_for_tomorrow_can_be_placed_at_night(self):
        self.assertTrue(
            self.order_is_valid('2027-01-12T23:30', '2027-01-13T13:00')
        )

    def test_collection_more_than_7_days_ahead_is_invalid(self):
        self.assertFalse(
            self.order_is_valid('2027-01-11T15:00', '2027-01-19T13:00')
        )
