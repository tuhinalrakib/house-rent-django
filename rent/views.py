from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.viewsets import ModelViewSet
from rent.models import Rent, Category, RentImage, Review
from rent import serializers
from api.permissions import IsAdminOrReadOnly


# Create your views here.
class HouseRentViewSet(ModelViewSet):
    queryset = Rent.objects.all()
    serializer_class = serializers.HouseRentSerializer
    permission_classes = [IsAdminOrReadOnly]
    http_method_names = ['get','post','patch','delete']

    
class RentImageViewSet(ModelViewSet):
    serializer_class = serializers.HouseRentImageSerializer
    permission_classes = [IsAdminOrReadOnly]
    
    def get_queryset(self):
        return RentImage.objects.filter(house_id=self.kwargs.get('rent_pk'))
    
    def perform_create(self, serializer):
        serializer.save(house_id=self.kwargs["rent_pk"])
    
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = serializers.CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    
class ReviewViewSet(ModelViewSet):
    serializer_class = serializers.ReviewSerializers
    permission_classes = [IsAdminOrReadOnly]
    
    def get_queryset(self):
        return Review.objects.filter(house_id = self.kwargs.get('rent_pk'))
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    def get_serializer_context(self):
        return {
            "request": self.request,
            'house_id': self.kwargs.get('rent_pk')
            }