from django.contrib import admin

from catalog.models import Category, Product

from django.contrib import admin
from .models import Product, ProductRating

class ProductAdmin(admin.ModelAdmin):
    # Fields to display in the list view of products
    list_display = ('name', 'price', 'created_at')

    # Fields to filter by in the sidebar
    list_filter = ('price', 'created_at')

    # Fields to search by
    search_fields = ('name', 'description','id')

    # Fields to make read-only in the admin form
    readonly_fields = ('created_at',)

    # Customize the order of fields in the add/change form
    # fieldsets = (
    #     (None, {
    #         'fields': ('name', 'description', 'price')
    #     }),
    #     ('Availability', {
    #         'fields': ('is_available',)
    #     }),
    #     ('Timestamps', {
    #         'fields': ('created_at',),
    #         'classes': ('collapse',) # Makes this section collapsible
    #     }),
    # )
    

admin.site.register(Product, ProductAdmin)

# Register your models here.

admin.site.register([Category])

admin.site.register(ProductRating)