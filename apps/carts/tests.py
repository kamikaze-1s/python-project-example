from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from apps.products.models import Product

User = get_user_model()


class CartAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='buyer', password='password123')
        self.client.force_authenticate(self.user)
        self.product = Product.objects.create(
            name='T-shirt',
            price=19.99,
            stock=50,
        )
        self.url = '/api/v1/cart/'

    def test_create_cart(self):
        payload = {
            'items': [
                {
                    'product': self.product.id,
                    'quantity': 2,
                    'unit_price': '19.99',
                }
            ]
        }
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response_data = response.data.get('data', response.data)
        self.assertEqual(response_data['user'], self.user.id)
