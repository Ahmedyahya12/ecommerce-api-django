

from django.urls import path
from . import views
urlpatterns = [
    path("products/",views.get_featured_products,name='product_list' ),
    path("products/search",views.search_products,name='product_search' ),
    path("products/<slug:slug>",views.product_detail,name='product_detail' ),
    path("categories/",views.list_category,name='list_category' ),
    path("categories/<slug:slug>",views.detail_category,name='detail_category' ),
    
]

