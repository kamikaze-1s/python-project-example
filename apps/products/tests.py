from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Category, Product


class ProductCRUDTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.base_url = '/api/v1/products/'
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            name='Laptop ABC',
            description='Laptop cấu hình trung bình',
            sku='LAP123',
            price=1500.00,
            stock=10,
            category=self.category,
        )

    def test_list_products(self):
        response = self.client.get(self.base_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        response_data = response.data.get('data', response.data)
        self.assertIn('results', response_data)
        self.assertEqual(len(response_data['results']), 1)
        self.assertEqual(response_data['results'][0]['name'], 'Laptop ABC')

    def test_create_product(self):
        payload = {
            'name': 'Điện thoại XYZ',
            'description': 'Smartphone màn hình lớn',
            'sku': 'PHONE123',
            'price': '799.99',
            'stock': 25,
            'category_id': self.category.id,
            'is_active': True,
        }
        response = self.client.post(self.base_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
        response_data = response.data.get('data', response.data)
        self.assertEqual(response_data['sku'], 'PHONE123')
        self.assertEqual(Product.objects.last().sku, 'PHONE123')

    def test_update_product(self):
        payload = {'price': '1400.00', 'stock': 8}
        response = self.client.patch(f'{self.base_url}{self.product.id}/', payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.product.refresh_from_db()
        self.assertEqual(str(self.product.price), '1400.00')
        self.assertEqual(self.product.stock, 8)

    def test_delete_product(self):
        response = self.client.delete(f'{self.base_url}{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Product.objects.filter(pk=self.product.id).exists())
