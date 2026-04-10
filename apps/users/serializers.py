from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'province', 'phone_number', 'is_premium', 'is_staff')
        read_only_fields = ('is_staff',)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'email', 'province')

    def create(self, validated_data):
        # Hàm create giúp mã hóa mật khẩu trước khi lưu vào DB
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password'],
            province=validated_data.get('province')
        )
        return user