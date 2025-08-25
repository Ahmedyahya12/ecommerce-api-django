# from django.dispatch import receiver
# from django.db.models.signals import post_save,post_delete,pre_save
# from orders.models import OrderItem

# @receiver(pre_save,sender=OrderItem)
# def update_stock_on_order(sender, instance, **kwargs):
#       if instance.pk:     
#          old_quantity=OrderItem.objects.filter(pk=instance.pk).quantity
#          diff=instance.quantity - old_quantity
#          instance.product.stock  -= diff 
#       else:
#          instance.product.stock =instance.quantity
      
#       instance.product.save()

# @receiver(post_delete,sender=OrderItem)
# def update_stock_on_delete(sender,instance, **kwargs):
#        product=instance.product
#        product.stock += instance.quantity
#        product.save()
    
            
            