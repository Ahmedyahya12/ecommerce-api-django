from rest_framework import serializers

from accounts.serializers import UserSerializer
from reviews.models import Review

class ReviewSerializer(serializers.ModelSerializer):
     user=UserSerializer()
     
     class Meta: 
          model=Review
          fields='__all__'
