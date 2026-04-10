from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Thêm các trường tùy chỉnh cho dân Data
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    province = models.CharField(max_length=100, blank=True, null=True)
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return self.username