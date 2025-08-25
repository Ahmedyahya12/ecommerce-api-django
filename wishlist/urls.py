

from django.urls import path
from . import views

urlpatterns = [
    path("wishlist/",views.get_wishlist,name='wishlist_list' ),
    path("wishlist/add/",views.add_to_wishlist,name='wishlist_add' ),
    path("wishlist/delete/<int:pk>",views.delete_to_wishlist,name='wishlist_delete' ),
    

]

