from rest_framework import serializers
from .models import Category, MenuItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name','description']

class MenuItemSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = MenuItem
        fields = ['id','category','category_name','name','description','price','image','is_avalible','created_at','updated_at',]
        read_only_fields = ['id','created_at','updated_at']

    def validate_image(self,image):
        if image and image.size > 5 * 1024 * 1024:
            raise serializers.ValidationError('image must be at most 5 MB.')
        return image