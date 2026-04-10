from rest_framework import serializers
from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_name', 'quantity', 'unit_price', 'subtotal']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True)
    total_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'total_amount', 'created_at', 'updated_at']
        read_only_fields = ['user', 'total_amount']

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        cart = Cart.objects.create(**validated_data)
        for item_data in items_data:
            product = item_data['product']
            unit_price = item_data.get('unit_price', product.price)
            CartItem.objects.create(
                cart=cart,
                product=product,
                quantity=item_data['quantity'],
                unit_price=unit_price,
            )
        return cart

    def update(self, instance, validated_data):
        items_data = validated_data.pop('items', [])

        for item_data in items_data:
            product = item_data['product']
            item, created = CartItem.objects.update_or_create(
                cart=instance,
                product=product,
                defaults={
                    'quantity': item_data['quantity'],
                    'unit_price': item_data.get('unit_price', product.price),
                },
            )

        return instance
