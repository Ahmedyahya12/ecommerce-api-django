from django.contrib import admin

from accounts.models import Coupon, CustomUser, CustomerAddress

# Register your models here.

admin.site.register([CustomUser,Coupon,CustomerAddress])

