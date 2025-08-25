from django.db import models
from django.conf import settings

from rest_framework.exceptions import ValidationError
from catalog.models import Product

class  WishList(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='wishlist',null=True)
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='wishlist')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
         return f'{self.user.username} - {self.product.name}'



