from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from restaurant.models import Booking, Menu
from restaurant.serializers import MenuSerializer


class IndexViewTest(TestCase):
    def test_index_renders_static_html(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Little Lemon')


class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(title='Pizza', price=10, inventory=20)
        Menu.objects.create(title='Pasta', price=12, inventory=15)
        self.client = APIClient()
        self.user = User.objects.create_user(username='tester', password='pass12345!')
        self.token = Token.objects.create(user=self.user)

    def test_getall(self):
        response = self.client.get('/api/menu/')
        expected = MenuSerializer(Menu.objects.all(), many=True).data
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, expected)

    def test_create_requires_auth(self):
        response = self.client.post('/api/menu/', {'title': 'Soup', 'price': 5, 'inventory': 3})
        self.assertEqual(response.status_code, 401)

    def test_create_update_delete_with_token(self):
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.post('/api/menu/', {'title': 'Soup', 'price': 5, 'inventory': 3})
        self.assertEqual(response.status_code, 201)
        pk = response.data['id']

        response = self.client.put(f'/api/menu/{pk}/', {'title': 'Soup', 'price': 6, 'inventory': 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Menu.objects.get(pk=pk).price, 6)

        response = self.client.delete(f'/api/menu/{pk}/')
        self.assertEqual(response.status_code, 204)


class BookingViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='tester', password='pass12345!')

    def test_bookings_require_auth(self):
        self.assertEqual(self.client.get('/api/bookings/').status_code, 401)

    def test_booking_crud(self):
        token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')
        data = {'name': 'Anna', 'no_of_guests': 2, 'booking_date': '2026-12-24T19:00:00Z'}
        response = self.client.post('/api/bookings/', data)
        self.assertEqual(response.status_code, 201)
        pk = response.data['id']
        self.assertEqual(self.client.get('/api/bookings/').status_code, 200)
        data['no_of_guests'] = 3
        self.assertEqual(self.client.put(f'/api/bookings/{pk}/', data).status_code, 200)
        self.assertEqual(Booking.objects.get(pk=pk).no_of_guests, 3)
        self.assertEqual(self.client.delete(f'/api/bookings/{pk}/').status_code, 204)


class AuthFlowTest(TestCase):
    def test_register_then_get_token(self):
        client = APIClient()
        response = client.post('/api/registration/', {
            'username': 'newuser', 'email': 'new@example.com', 'password': 'S3cure-pass-987',
        })
        self.assertEqual(response.status_code, 201)
        response = client.post('/api/api-token-auth/', {
            'username': 'newuser', 'password': 'S3cure-pass-987',
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.data)
