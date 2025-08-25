

from django.urls import path
from . import views
urlpatterns = [
    path("cart/<str:cart_code>",views.get_cart,name='detail_cart' ),
    path("cart/add/",views.add_product_to_cart,name='cart_add' ),
    path("cart/item/update/",views.update_cart_item_quantity,name='cart_item_update' ),
    path("cart/item/delete/<int:pk>",views.remove_cart_item,name='cart-item-delete' ),
    path("cart/apply-coupon/",views.apply_coupon,name='cart-apply-coupon' ),
   
]

