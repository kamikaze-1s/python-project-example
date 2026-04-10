import logging

from rest_framework import filters, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Order
from .serializers import OrderCreateSerializer, OrderSerializer

logger = logging.getLogger(__name__)


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related('shipping_address', 'user').prefetch_related('items__product').order_by('id')
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['status', 'shipping_address__city', 'shipping_address__country', 'user__username', 'user__email']
    ordering_fields = ['id', 'placed_at', 'total_amount', 'status']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return OrderCreateSerializer
        return OrderSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset
        return self.queryset.filter(user=user)

    @action(detail=True, methods=['post'], url_path='change-status')
    def change_status(self, request, pk=None):
        logger.info('Order change_status called for order=%s by user=%s', pk, request.user)
        order = self.get_object()
        if not request.user.is_staff and request.user != order.user:
            return Response({'status': 'error', 'message': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)

        status_value = request.data.get('status')
        if not status_value:
            return Response({'status': 'error', 'message': 'status field is required'}, status=status.HTTP_400_BAD_REQUEST)

        order.status = status_value
        order.save(update_fields=['status'])
        return Response({'status': 'success', 'data': self.get_serializer(order).data})
