import logging

from rest_framework import filters, generics, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import UserSerializer, RegisterSerializer
from django.contrib.auth import get_user_model

logger = logging.getLogger(__name__)

User = get_user_model()

# View Đăng ký
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

# View lấy thông tin User đang đăng nhập
class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['username', 'email', 'phone_number', 'province']
    ordering_fields = ['id', 'username', 'date_joined', 'is_premium']

    def get_serializer_class(self):
        if self.action == 'create':
            return RegisterSerializer
        return UserSerializer

    @action(detail=True, methods=['post'], url_path='toggle-premium')
    def toggle_premium(self, request, pk=None):
        user = self.get_object()
        user.is_premium = not user.is_premium
        user.save(update_fields=['is_premium'])
        logger.info('User premium toggled for user=%s by admin=%s', user.username, request.user.username)
        return Response({'status': 'success', 'data': UserSerializer(user).data})
