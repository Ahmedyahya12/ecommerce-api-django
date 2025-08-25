from rest_framework import serializers
from django.db.models import Count
from accounts.serializers import UserSerializer
from catalog.models import Category, Product, ProductRating
from reviews.serializers import ReviewSerializer
class ProductRatingSerializer(serializers.ModelSerializer):
     
     class Meta:
         model=ProductRating
         fields=['id','product','average_rating','total_reviews']

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['id','name','slug','image','brand','price']
        

class ProductDetailSerializer(serializers.ModelSerializer):
    similar_products=ProductListSerializer(source='category.products',many=True,read_only=True)
    reviews=ReviewSerializer(many=True)
    product_ratings=ProductRatingSerializer(many=True,source='ratings')
    poor_review = serializers.SerializerMethodField()
    fair_review = serializers.SerializerMethodField()
    good_review = serializers.SerializerMethodField()
    very_good_review = serializers.SerializerMethodField()
    excellent_review=serializers.SerializerMethodField()
   
    def get_poor_review(self, product):
        poor_review_count = product.reviews.filter(rating=1).count()
        return poor_review_count
    
    def get_fair_review(self, product):
        fair_review_count = product.reviews.filter(rating=2).count()
        return fair_review_count
    
    def get_good_review(self, product):
        good_review_count = product.reviews.filter(rating=3).count()
        return good_review_count
    
    def get_very_good_review(self, product):
        very_good_review_count = product.reviews.filter(rating=4).count()
        return very_good_review_count

  
    def get_excellent_review(self, product):
        excellent_review_count = product.reviews.filter(rating=5).count()
        return excellent_review_count
          
          
          

    class Meta:
        model=Product 
        fields=['id','name','slug','image','description','price','similar_products','reviews','product_ratings',"poor_review", "fair_review", "good_review",
                  "very_good_review",'excellent_review']

class CategoryListSerializer(serializers.ModelSerializer):

    class Meta:
        model=Category
        fields=['id','name','image','slug']

class CategoryDetailSerializer(serializers.ModelSerializer):
    products=ProductListSerializer(many=True,read_only=True)
    class Meta:
        model=Category
        fields=['id','name','image','slug','products']


