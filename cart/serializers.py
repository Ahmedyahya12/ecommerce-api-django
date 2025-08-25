from decimal import Decimal
from  rest_framework import serializers

from cart.models import Cart, CartItem
from catalog.models import Product
from catalog.serializers import ProductListSerializer


class CartItemSerializer(serializers.ModelSerializer):
    #  products=serializers.SerializerMethodField() 
     product=ProductListSerializer(read_only=True)
     sub_total=serializers.SerializerMethodField()

    #  def get_products(self,cartItem):
    #       product=Product.objects.get(id=cartItem.product)
    #       serializer=ProductListSerializer(product)
    #       return serializer.data

     def get_sub_total(self,cartItem):
          total=(cartItem.product.price) * cartItem.quantity
          return total
     
     class Meta:
          model=CartItem
          fields=['id','cart','product','quantity','sub_total',]

class cartSerializer(serializers.ModelSerializer):
     
     cartItems=CartItemSerializer(many=True,read_only=True)
     taxes=serializers.SerializerMethodField()
     Shipping_fee=serializers.SerializerMethodField()
     
     def get_Shipping_fee(self,cart):
          cart_items=cart.cartItems.all()
          nbrProd=sum([item.quantity for item in cart_items])
          
          if nbrProd <=4:
               Shipping_fee=10
          else :
               Shipping_fee=500
          
          return Shipping_fee

     def get_taxes(self,cart):
           cart_items=cart.cartItems.all()
           nbrProd=sum([item.quantity for item in cart_items])
           sub_total=sum([item.product.price *item.quantity  for item in cart_items])

           if nbrProd <=2 :
                tax=0
           elif nbrProd <=5:
                tax=sub_total * Decimal(0.05)
           else:
                tax=sub_total * Decimal(0.1)
          
           return tax


     
     class Meta: 
          model=Cart
          fields=['cart_code','cartItems','taxes','Shipping_fee','subtotal']

