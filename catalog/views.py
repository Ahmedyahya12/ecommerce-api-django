from rest_framework.response import Response
from catalog.filters import ProductFilter
from catalog.models import Category, Product
from catalog.serializers import CategoryDetailSerializer, CategoryListSerializer, ProductDetailSerializer, ProductListSerializer
from rest_framework.decorators import api_view
from django.db.models import Q
from catalog.services.products.product_services import ProductService
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.conf import settings


@api_view(['GET'])
def get_featured_products(request):

    """List featured products with filtering and pagination."""

    
    page_size = getattr(settings,"DEFAULT_PAGE_SIZE",1)
    products = Product.objects.filter(featured=True)
    qs_filtered = ProductFilter(request.GET, queryset=products).qs
    result_page, paginator = ProductService.get_paginated_products(qs_filtered, request, page_size)
    serializer = ProductListSerializer(result_page, many=True)
    return paginator.get_paginated_response({
        'products': serializer.data,
        'page_size': page_size
    })


@api_view(['GET'])
def search_products(request):
    """Search products by name or category."""


    query = request.query_params.get("query")
    if not query:
        return Response({'error': 'No query provided'}, status=status.HTTP_400_BAD_REQUEST)
    page_size=getattr(settings,'DEFAULT_PAGE_SIZE',3)
    qs_filtered = Product.objects.filter(Q(name__icontains=query) | Q(category__name__icontains=query))
    result_page, paginator = ProductService.get_paginated_products(qs_filtered, request, page_size=2)
    serializer = ProductListSerializer(result_page, many=True)
    return paginator.get_paginated_response({
        'products':serializer.data
    })
    

@api_view(['GET'])
def product_detail(request, slug):

    """Get product details by slug."""
  
    product = get_object_or_404(Product, slug=slug)
    serializer = ProductDetailSerializer(product)
    return Response(serializer.data)


@api_view(['GET'])
def list_category(request):
    """List all categories."""
    categories = Category.objects.all().order_by('-id')
    serializer = CategoryListSerializer(categories, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def detail_category(request, slug):
    """Get category details by slug."""
    category = get_object_or_404(Category, slug=slug)
    serializer = CategoryDetailSerializer(category)
    return Response(serializer.data)
