from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from catalog.models import Product, ProductRating
from common.user_account import User
from reviews.models import Review
from reviews.serializers import ReviewSerializer
from rest_framework.response import Response
from django.db.models import Avg,Sum,Count


@api_view(['POST'])
def add_review(request):
    data=request.data 
    rating=data['rating']
    review_text=data['review']
    product_id=data['product']
    user_email=data['user']
    user=get_object_or_404(User,email=user_email)
    product=get_object_or_404(Product,id=product_id)   
    review=Review.objects.create(user=user,product=product,rating=rating,review=review_text)
    serializer=ReviewSerializer(review)
    return Response(serializer.data)

@api_view(['PUT'])
def update_review(request,pk):
    data=request.data 
    rating=data['rating']
    review_text=data['review']
    review_instance=get_object_or_404(Review,id=pk)
    review_instance.rating=rating
    review_instance.review=review_text
    review_instance.save()
    serializer=ReviewSerializer(review_instance)
    return Response(serializer.data)

@api_view(['DELETE'])
def delete_review(request,pk):
    review=get_object_or_404(Review,id=pk)
    review.delete()
    return Response({'detail':'Product review delete successfully'})

