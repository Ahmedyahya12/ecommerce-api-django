from django.shortcuts import render
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from catalog.models import Product
from wishlist.models import WishList
from wishlist.serializers import WishListSerializer

User=get_user_model()

@api_view(['GET'])
def get_wishlist(request):
    Wish_lists=WishList.objects.all()
    serializer=WishListSerializer(Wish_lists,many=True)
    return Response({'Wish_lists':serializer.data})


@api_view(['POST'])
def add_to_wishlist(request): 
    data=request.data 
    product_id=data['product']
    email=data['email']
    serializer=WishListSerializer(data=data)  
    serializer.is_valid(raise_exception=True)
    product=get_object_or_404(Product,id=product_id)
    user=get_object_or_404(User,email=email)
    wishlist=WishList.objects.filter(product=product,user=user)
    if wishlist.exists():
        wishlist.delete()   
        return Response({'detail':'Wishlist deleted successfully'})
    
    new_wishlist=WishList.objects.create(user=user,product=product)
    serializer=WishListSerializer(new_wishlist)
    

    return Response(serializer.data)

@api_view(['DELETE'])
def delete_to_wishlist(request,pk):
    wishlist=get_object_or_404(WishList,id=pk)
    wishlist.delete()
    return Response({'detail':'wishlist delete successfully'})

    

 
   