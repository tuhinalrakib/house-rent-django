from rent.models import Rent, Category, RentImage, Review
from rest_framework import serializers
from django.contrib.auth import get_user_model

class HouseRentImageSerializer(serializers.ModelSerializer):
    image = serializers.ImageField()
    class Meta:
        model = RentImage
        fields = ["id", "image"]

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]

class HouseRentSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all()
    )
    images = HouseRentImageSerializer(many=True, read_only=True)
    class Meta:
        model = Rent
        fields = ["id", "name", "location", "price", "category", "images"]

    def validate_price(self, price):
        if price < 0:
            raise serializers.ValidationError("Price could not be negative")
        return price
    

class SimpleUserSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField(
        method_name="get_current_user_name"
    )
    class Meta:
        model = get_user_model()
        fields = ["id", "name"]
    
    def get_current_user_name(self,obj):
        return obj.get_full_name()
    
"""REVIEW SERIALIZERS"""
class ReviewSerializers(serializers.ModelSerializer):
    user = serializers.SerializerMethodField(
        method_name="get_user"
    )
    
    class Meta:
        model = Review
        fields = ["id",'user', 'house','ratings',"comment",]
        read_only_fields = ["user","house"]
    
    def get_user(self, obj):
        return SimpleUserSerializer(obj.user).data
    
    def create(self, validated_data):
        house_id = self.context['house_id']
        request = self.context["request"]
        user = request.user if request else None
        
        validated_data.pop("user", None)
        
        return Review.objects.create(
            user=user,
            house_id=house_id, 
            **validated_data
            )