from django.shortcuts import render
from rest_framework import viewsets
from .models import Category, Car
from .Serializers import CategorySerializer, CarSerializer  


# Create your views here.
class Carview(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class Categoryview(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer