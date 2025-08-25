

from django.urls import path
from . import views

urlpatterns = [
    path("orders/",views.get_my_orders,name='my_orders' ),
     path("orders/add",views.add_order,name='add_order' ),
     path("orders/cancel/<int:pk>",views.cancel_order,name='cancel_order' ),
]


