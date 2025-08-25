from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404

from catalog.models import Product
class ProductService:

     @staticmethod
     def get_paginated_products(queryset,request,page_size=2):
          
          paginator=PageNumberPagination()
          paginator.page_size=page_size
          result_page=paginator.paginate_queryset(queryset=queryset,request=request)

          return result_page,paginator
     
     @staticmethod
     def get_product(pk):
          return get_object_or_404(Product,id=pk)