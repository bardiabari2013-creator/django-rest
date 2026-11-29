from rest_framework import serializers
# from django import forms
from .models import products
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = products
        fields = ['title','description',"price"]