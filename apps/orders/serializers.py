from rest_framework import serializers
from .models import Order, OrderItem, ShippingAddress
from apps.products.models import Product


class ShippingAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingAddress
        fields = [
            'full_name',
            'address_line1',
            'address_line2',
            'city',
            'postal_code',
            'country',
        ]


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'unit_price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    shipping_address = ShippingAddressSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'user',
            'status',
            'total_amount',
            'placed_at',
            'updated_at',
            'shipping_address',
            'items',
        ]


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    shipping_address = ShippingAddressSerializer()

    class Meta:
        model = Order
        fields = ['id', 'status', 'shipping_address', 'items']
        read_only_fields = ['status']

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        shipping_data = validated_data.pop('shipping_address')
        user = self.context['request'].user

        order = Order.objects.create(user=user, **validated_data)
        ShippingAddress.objects.create(order=order, **shipping_data)

        for item_data in items_data:
            product = item_data['product']
            unit_price = item_data.get('unit_price', product.price)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item_data['quantity'],
                unit_price=unit_price,
            )

        order.update_total()
        return order
