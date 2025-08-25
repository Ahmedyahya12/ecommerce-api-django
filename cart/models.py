from django.db import models

from catalog.models import Product

# Create your models here.



class Cart(models.Model):
    cart_code=models.CharField(max_length=80,unique=True)
    create_at=models.DateTimeField(auto_now_add=True,null=True)
    updated_at=models.DateTimeField(auto_now=True)
    subtotal =models.DecimalField(default=0.0,max_digits=10,decimal_places=2)

    def update_subtotal(self):
        total = sum([item.product.price * item.quantity for item in self.cartItems.all()])
        self.subtotal = total
        self.save()
    
    def __str__(self):
        return f'{self.cart_code}'
    
class CartItem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,null=True,related_name='cartItems')
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True,related_name='cartItems')
    quantity=models.PositiveIntegerField(default=1)
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.cart.update_subtotal()

    def delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)
        self.cart.update_subtotal()
    
    def __str__(self):
        return f'{self.quantity} x {self.product.name} in {self.cart.cart_code}'