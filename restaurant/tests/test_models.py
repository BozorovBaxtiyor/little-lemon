from datetime import datetime, timezone
from decimal import Decimal

from django.test import TestCase

from restaurant.models import Booking, Menu


class MenuTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(title='IceCream', price=80, inventory=100)
        self.assertEqual(str(item), 'IceCream : 80')

    def test_price_stored(self):
        item = Menu.objects.create(title='Greek Salad', price=Decimal('12.50'), inventory=5)
        item.refresh_from_db()
        self.assertEqual(item.price, Decimal('12.50'))


class BookingTest(TestCase):
    def test_create_booking(self):
        booking = Booking.objects.create(
            name='John', no_of_guests=4,
            booking_date=datetime(2026, 12, 24, 19, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(Booking.objects.count(), 1)
        self.assertIn('John', str(booking))
