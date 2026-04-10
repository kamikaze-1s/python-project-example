import random
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from django.contrib.auth import get_user_model

from apps.products.models import Category, Product
from apps.orders.models import Order, OrderItem, ShippingAddress, OrderStatus
from apps.carts.models import Cart, CartItem


class Command(BaseCommand):
    help = 'Seed the database with sample ecommerce data.'

    def handle(self, *args, **options):
        User = get_user_model()

        self.stdout.write('Seeding ecommerce data...')

        categories = [
            {'name': 'Electronics', 'slug': 'electronics'},
            {'name': 'Home & Kitchen', 'slug': 'home-kitchen'},
            {'name': 'Fashion', 'slug': 'fashion'},
            {'name': 'Books', 'slug': 'books'},
        ]

        for category_data in categories:
            Category.objects.update_or_create(
                slug=category_data['slug'],
                defaults={'name': category_data['name']},
            )

        self.stdout.write(f'Created {Category.objects.count()} categories')

        product_data = [
            {
                'name': 'Wireless Noise Cancelling Headphones',
                'sku': 'ELEC-001',
                'description': 'High-quality wireless headphones with active noise cancellation.',
                'category_slug': 'electronics',
                'price': 199.99,
                'stock': 45,
                'image_url': 'https://example.com/images/headphones.jpg',
            },
            {
                'name': 'Smart Home Speaker',
                'sku': 'ELEC-002',
                'description': 'Voice assistant speaker for music, automation, and home control.',
                'category_slug': 'electronics',
                'price': 89.90,
                'stock': 55,
                'image_url': 'https://example.com/images/speaker.jpg',
            },
            {
                'name': 'Chef Knife Set',
                'sku': 'HOME-001',
                'description': 'Professional stainless steel chef knife set with wooden block.',
                'category_slug': 'home-kitchen',
                'price': 79.90,
                'stock': 120,
                'image_url': 'https://example.com/images/knives.jpg',
            },
            {
                'name': 'Cotton Bed Sheet Set',
                'sku': 'HOME-002',
                'description': 'Soft and breathable bed sheet set in neutral tones.',
                'category_slug': 'home-kitchen',
                'price': 59.50,
                'stock': 80,
                'image_url': 'https://example.com/images/sheets.jpg',
            },
            {
                'name': 'Men Classic Sneakers',
                'sku': 'FASH-001',
                'description': 'Comfortable everyday sneakers with classic design.',
                'category_slug': 'fashion',
                'price': 69.99,
                'stock': 70,
                'image_url': 'https://example.com/images/sneakers.jpg',
            },
            {
                'name': 'Women Summer Dress',
                'sku': 'FASH-002',
                'description': 'Lightweight summer dress for casual wear.',
                'category_slug': 'fashion',
                'price': 44.00,
                'stock': 35,
                'image_url': 'https://example.com/images/dress.jpg',
            },
            {
                'name': 'Bestselling Business Book',
                'sku': 'BOOK-001',
                'description': 'A practical guide to productivity and leadership.',
                'category_slug': 'books',
                'price': 24.99,
                'stock': 150,
                'image_url': 'https://example.com/images/book1.jpg',
            },
            {
                'name': 'Children Story Book',
                'sku': 'BOOK-002',
                'description': 'Illustrated children storybook with moral lessons.',
                'category_slug': 'books',
                'price': 12.50,
                'stock': 90,
                'image_url': 'https://example.com/images/book2.jpg',
            },
        ]

        extra_products = []
        extra_products += [
            {
                'name': f'Wireless Charger {i}',
                'sku': f'ELEC-{100 + i}',
                'description': 'Fast wireless charger for smartphones and small devices.',
                'category_slug': 'electronics',
                'price': 19.99 + i,
                'stock': 30 + i * 2,
                'image_url': 'https://example.com/images/charger.jpg',
            }
            for i in range(1, 6)
        ]
        extra_products += [
            {
                'name': f'Kitchen Organizer {i}',
                'sku': f'HOME-{100 + i}',
                'description': 'Space-saving kitchen organizer for utensils and tools.',
                'category_slug': 'home-kitchen',
                'price': 14.50 + i,
                'stock': 50 + i * 3,
                'image_url': 'https://example.com/images/organizer.jpg',
            }
            for i in range(1, 6)
        ]
        extra_products += [
            {
                'name': f'Fashion Accessory {i}',
                'sku': f'FASH-{100 + i}',
                'description': 'Modern accessory to complete your outfit.',
                'category_slug': 'fashion',
                'price': 24.99 + i,
                'stock': 40 + i * 2,
                'image_url': 'https://example.com/images/accessory.jpg',
            }
            for i in range(1, 6)
        ]
        extra_products += [
            {
                'name': f'Notebook Collection {i}',
                'sku': f'BOOK-{100 + i}',
                'description': 'Premium notebook set for notes and journaling.',
                'category_slug': 'books',
                'price': 9.99 + i,
                'stock': 60 + i * 4,
                'image_url': 'https://example.com/images/notebook.jpg',
            }
            for i in range(1, 6)
        ]

        product_data.extend(extra_products)

        for product_item in product_data:
            category = Category.objects.get(slug=product_item['category_slug'])
            Product.objects.update_or_create(
                sku=product_item['sku'],
                defaults={
                    'name': product_item['name'],
                    'description': product_item['description'],
                    'category': category,
                    'price': product_item['price'],
                    'stock': product_item['stock'],
                    'image_url': product_item['image_url'],
                    'is_active': True,
                },
            )

        self.stdout.write(f'Created {Product.objects.count()} products')

        sample_users = [
            {'username': 'admin', 'email': 'admin@example.com', 'is_staff': True, 'is_superuser': True, 'province': 'Ho Chi Minh'},
            {'username': 'alice', 'email': 'alice@example.com', 'province': 'Ha Noi'},
            {'username': 'bob', 'email': 'bob@example.com', 'province': 'Da Nang'},
        ]

        for user_data in sample_users:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'province': user_data.get('province', ''),
                    'is_staff': user_data.get('is_staff', False),
                    'is_superuser': user_data.get('is_superuser', False),
                },
            )
            if created:
                user.set_password('password123')
                user.save()

        self.stdout.write(f'Created {User.objects.count()} users')

        basic_users = User.objects.filter(username__in=['alice', 'bob'])
        if not basic_users.exists():
            self.stdout.write(self.style.WARNING('No basic users found for cart/order seeding.'))
            return

        Cart.objects.all().delete()
        Order.objects.all().delete()

        products = list(Product.objects.all())

        for user in basic_users:
            cart = Cart.objects.create(user=user)
            for product in random.sample(products, k=2):
                CartItem.objects.create(
                    cart=cart,
                    product=product,
                    quantity=random.randint(1, 3),
                    unit_price=product.price,
                )

            order = Order.objects.create(user=user, status=OrderStatus.PAID)
            shipping = ShippingAddress.objects.create(
                order=order,
                full_name=f'{user.username.title()} Nguyen',
                address_line1='123 Example Street',
                address_line2='Apartment 5B',
                city='Ho Chi Minh' if user.username == 'alice' else 'Da Nang',
                postal_code='700000' if user.username == 'alice' else '550000',
                country='Vietnam',
            )

            order_items = random.sample(products, k=2)
            for product in order_items:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=random.randint(1, 4),
                    unit_price=product.price,
                )

            order.update_total()

        self.stdout.write(self.style.SUCCESS('Seed data completed successfully.'))
