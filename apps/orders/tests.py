from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from apps.products.models import Product
from .models import Order

User = get_user_model()


class OrderAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='customer', password='password123')
        self.client.force_authenticate(self.user)
        self.product = Product.objects.create(
            name='Sneaker X',
            price=120.00,
            stock=20,
        )
        self.url = '/api/v1/orders/'

    def test_create_order(self):
        payload = {
            'shipping_address': {
                'full_name': 'Customer Name',
                'address_line1': '123 Street',
                'address_line2': '',
                'city': 'Hanoi',
                'postal_code': '100000',
                'country': 'Vietnam',
            },
            'items': [
                {
                    'product': self.product.id,
                    'quantity': 2,
                    'unit_price': '120.00',
                }
            ]
        }
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(Order.objects.first().total_amount, 240.00)
