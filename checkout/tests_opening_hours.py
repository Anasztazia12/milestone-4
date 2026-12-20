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

    def test_collection_in_one_hour_is_valid(self):
        self.assertTrue(
            self.order_is_valid('2027-01-12T14:00', '2027-01-12T15:00')
        )

    def test_collection_needs_one_hour_to_prepare(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T14:00', '2027-01-12T14:45')
        )

    def test_collection_in_the_past_is_invalid(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T14:00', '2027-01-12T13:00')
        )

    def test_collection_at_3am_is_invalid(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T01:00', '2027-01-12T03:00')
        )

    def test_orders_are_only_for_today(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T14:00', '2027-01-13T14:00')
        )

    def test_orders_start_at_half_past_eleven(self):
        self.assertFalse(
            self.order_is_valid('2027-01-12T11:15', '2027-01-12T13:00')
        )
        self.assertTrue(
            self.order_is_valid('2027-01-12T11:30', '2027-01-12T12:30')
        )

    def test_tuesday_orders_stop_at_8pm(self):
        self.assertTrue(
            self.order_is_valid('2027-01-12T20:00', '2027-01-12T21:00')
        )
        self.assertFalse(
            self.order_is_valid('2027-01-12T20:15', '2027-01-12T21:15')
        )

    def test_friday_and_saturday_orders_stop_at_10pm(self):
        self.assertTrue(
            self.order_is_valid('2027-01-15T22:00', '2027-01-15T23:00')
        )
        self.assertTrue(
            self.order_is_valid('2027-01-16T22:00', '2027-01-16T23:00')
        )
        self.assertFalse(
            self.order_is_valid('2027-01-16T22:15', '2027-01-16T23:15')
        )
