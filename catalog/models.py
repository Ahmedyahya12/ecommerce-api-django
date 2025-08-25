from django.db import models

from django.utils.text import slugify

# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=100,null=True,blank=True)
    slug=models.SlugField(unique=True,null=True,blank=True)
    image=models.ImageField(upload_to='category_img',null=True,blank=True)
    def save(self, *args, **kwargs):
        if not self.slug:  
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


    def __str__(self):
        return f'{self.name}'
    

class Product(models.Model):
     
   name=models.CharField(max_length=50,null=True,blank=True)
   price=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
   description=models.TextField(null=True,blank=True)
   image=models.ImageField(null=True,upload_to='product_img',blank=True)
   slug=models.CharField(unique=True,null=True,blank=True)
   featured=models.BooleanField(default=True)
   brand=models.CharField(max_length=100,null=True,blank=True)
   category=models.ForeignKey(Category,related_name='products',null=True,blank=True,on_delete=models.SET_NULL)
   created_at=models.DateTimeField(auto_now_add=True,null=True)
   stock=models.PositiveIntegerField(default=10)
   updated_at=models.DateTimeField(auto_now=True,null=True)

  


   def save(self,*args,**kwargs):
       
       if not self.slug:
           self.slug=slugify(self.name)
           unique_slug=self.slug
           counter=1
           
           if Product.objects.filter(slug=unique_slug).exists():
                unique_slug=f'{self.slug}-{counter}'
                counter +=1
           self.slug=unique_slug
                
       super().save(*args,**kwargs)
   def __str__(self):
       return f'{self.name} -ID {self.id}-  {self.price}'


class ProductRating(models.Model):
     product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='ratings')
     average_rating=models.FloatField(default=0.0)
     total_reviews=models.PositiveIntegerField(default=0)
     def __str__(self):
       return f'{self.product.name} - {self.average_rating} ({self.total_reviews} reviews)'
