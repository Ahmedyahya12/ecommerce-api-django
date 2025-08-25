from rest_framework import serializers

from accounts.serializers import UserSerializer
from catalog.serializers import ProductListSerializer
from wishlist.models import WishList


class WishListSerializer(serializers.ModelSerializer):
    product=ProductListSerializer(read_only=True)
    user=UserSerializer(read_only=True)
    class Meta: 
         model=WishList
         fields=['id','product','user','created_at']
