import logging

from rest_framework import filters, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer

logger = logging.getLogger(__name__)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True).order_by('id')
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'sku', 'category__name']
    ordering_fields = ['id', 'price', 'stock', 'created_at']

    @action(detail=False, methods=['get'], url_path='filter-category')
    def filter_category(self, request):
        category_slug = request.query_params.get('category')
        logger.info('Product filter_category called with category=%s', category_slug)
        if not category_slug:
            return Response({'status': 'error', 'message': 'category query param is required'}, status=status.HTTP_400_BAD_REQUEST)

        products = self.get_queryset().filter(category__slug=category_slug)
        page = self.paginate_queryset(products)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(products, many=True)
        return Response({'status': 'success', 'data': serializer.data})

    @action(detail=True, methods=['post'], url_path='set-stock')
    def set_stock(self, request, pk=None):
        logger.info('Product set_stock called for product_id=%s', pk)
        product = self.get_object()
        stock = request.data.get('stock')
        if stock is None:
            return Response({'status': 'error', 'message': 'stock field is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            product.stock = int(stock)
            product.save(update_fields=['stock'])
            return Response({'status': 'success', 'data': self.get_serializer(product).data})
        except (TypeError, ValueError):
            logger.warning('Invalid stock value: %s', stock)
            return Response({'status': 'error', 'message': 'stock must be an integer'}, status=status.HTTP_400_BAD_REQUEST)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('id')
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'slug']
    ordering_fields = ['id', 'name']
