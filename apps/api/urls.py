from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import FuelPriceViewSet

router = DefaultRouter()
router.register(r'fuel-prices', FuelPriceViewSet)

urlpatterns = [
    path('admin/', admin.site.手admin.urls),
    path('api/v1/', include(router.urls)), # URL sẽ là http://localhost:8000/api/v1/fuel-prices/
]