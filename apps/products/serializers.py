from rest_framework import serializers
from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source='category',
        queryset=Category.objects.all(),
        write_only=True,
        required=False,
    )

    class Meta:
        model = Product
        fields = (
            'id',
            'name',
            'description',
            'sku',
            'price',
            'stock',
            'image_url',
            'is_active',
            'category',
            'category_id',
            'created_at',
            'updated_at',
        )
