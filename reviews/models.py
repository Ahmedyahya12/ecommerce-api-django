from django.db import models
from django.conf import settings
from catalog.models import Product

class RATING_CHOICE(models.IntegerChoices):
    POOR = 1, '1 - Poor'
    FAIR = 2, '2 - Fair'
    GOOD = 3, '3 - Good'
    VERY_GOOD = 4, '4 - Very Good'
    EXCELLENT = 5, '5 - Excellent'

    #  
    
class Review(models.Model):
    rating = models.IntegerField(choices=RATING_CHOICE.choices)
    review=models.TextField()
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='reviews',null=True )
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='reviews')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    def __str__(self):
        return f'{self.product.name}-- {self.rating}⭐'