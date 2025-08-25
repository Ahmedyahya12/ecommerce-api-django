from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from accounts.models import Coupon
from cart.models import Cart, CartItem
from django.shortcuts import get_object_or_404
from cart.serializers import CartItemSerializer, cartSerializer
from cart.services.cart_serivice import CouponError, apply_coupon_to_cart
from catalog.models import Product

@api_view(['GET'])
def get_cart(request,cart_code):
    cart=get_object_or_404(Cart,cart_code=cart_code)
    serializer=cartSerializer(cart)
    return Response(serializer.data)


@api_view(['POST'])
def add_product_to_cart(request):
    data=request.data
    cart,created=Cart.objects.get_or_create(cart_code=data['cart_code'])      
    product_instance=get_object_or_404(Product,id=data['product_id']) 
    cart_item,item_created=CartItem.objects.get_or_create(cart=cart,product=product_instance)
    if not item_created :
        cart_item.quantity += data.get('quantity',1)
    else:
        cart_item.quantity =data.get('quantity',1)
    cart_item.save() 
    serializer=cartSerializer(cart)
    return Response(serializer.data)


@api_view(['PUT']) 
def update_cart_item_quantity(request):
    data=request.data
    cartItem=get_object_or_404(CartItem,id=data['item_id'])
    quantity=int(data['quantity'])
    cartItem.quantity =quantity
    cartItem.save()
    serializer=CartItemSerializer(cartItem)
    return Response({'data':serializer.data,'message':'cartItem quantity updated successfully'})

@api_view(['DELETE'])
def remove_cart_item(request,pk):
    carItem=get_object_or_404(CartItem,id=pk)
    carItem.delete() 
    return Response({'message':'cartItem delete successfully'})

@api_view(['POST'])
def apply_coupon(request):
    cart_code = request.data['cart_code']
    coupon_code = request.data['coupon_code']
    coupon = get_object_or_404(Coupon, code=coupon_code)
    cart = get_object_or_404(Cart, cart_code=cart_code)
    try :
        result=apply_coupon_to_cart(cart,coupon)
        return Response(result)
    except CouponError  as e:
        return Response({'error':str(e)})


    