import logging

from rest_framework import filters, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Cart
from .serializers import CartSerializer

logger = logging.getLogger(__name__)


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.prefetch_related('items__product').order_by('id')
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__username', 'user__email', 'items__product__name']
    ordering_fields = ['id', 'updated_at', 'created_at']

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        try:
            serializer.save(user=self.request.user)
        except Exception as exc:
            logger.exception('Failed to create cart for user=%s', self.request.user)
            raise

    @action(detail=True, methods=['post'], url_path='add-item')
    def add_item(self, request, pk=None):
        logger.info('Cart add_item called for cart=%s by user=%s', pk, request.user)
        try:
            cart = self.get_object()
            product_id = request.data.get('product')
            quantity = request.data.get('quantity', 1)

            if not product_id:
                logger.warning('Cart add_item missing product id for cart=%s by user=%s', pk, request.user)
                return Response({'status': 'error', 'message': 'product id is required'}, status=status.HTTP_400_BAD_REQUEST)

            try:
                quantity = int(quantity)
            except (TypeError, ValueError):
                logger.warning('Cart add_item invalid quantity=%s for cart=%s by user=%s', quantity, pk, request.user)
                return Response({'status': 'error', 'message': 'quantity must be an integer'}, status=status.HTTP_400_BAD_REQUEST)

            data = {
                'cart': cart.id,
                'product': product_id,
                'quantity': quantity,
                'unit_price': request.data.get('unit_price'),
            }
            serializer = self.get_serializer(cart, data={'items': [data]}, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({'status': 'success', 'data': serializer.data})
        except Exception as exc:
            logger.exception('Failed to add item to cart %s for user=%s', pk, request.user)
            return Response(
                {'status': 'error', 'message': 'Unable to add item to cart', 'detail': str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
