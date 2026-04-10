from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import FuelPrice
from .serializers import FuelPriceSerializer

class FuelPriceViewSet(viewsets.ModelViewSet):
    queryset = FuelPrice.objects.all()
    serializer_class = FuelPriceSerializer