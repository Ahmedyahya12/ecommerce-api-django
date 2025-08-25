# my_app/signals.py
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from orders.models import OrderItem
from catalog.models import Product


@receiver(post_save, sender=OrderItem)
def decrease_stock_on_order(sender, instance, created, **kwargs):
    product = instance.product
    if created:  
        product.stock -= instance.quantity
        product.save()
    else:
        # si l’OrderItem est mis à jour (ex: quantité modifiée)

        old_quantity = instance.__class__.objects.get(pk=instance.pk).quantity
        diff = instance.quantity - old_quantity
        product.stock -= diff
        product.save()

# Quand un OrderItem est supprimé (ex: commande annulée)
@receiver(pre_save, sender=OrderItem)
def update_stock_on_order(sender, instance, **kwargs):
    if instance.pk:  # يعني object موجود (update)
        old_quantity = OrderItem.objects.get(pk=instance.pk).quantity
        diff = instance.quantity - old_quantity
        instance.product.stock -= diff
    else:  # يعني create جديد
        instance.product.stock -= instance.quantity  

    instance.product.save()

@receiver(post_delete, sender=OrderItem)
def restore_stock_on_cancel(sender, instance, **kwargs):
    product = instance.product
    product.stock += instance.quantity
    product.save()


# @api_view(['DELETE'])
# def cancel_order(request, pk):
#     order = get_object_or_404(Order, id=pk)
    
#     if order.order_status != OrderStatus.CANCELLED:
#         # إعادة المخزون لكل OrderItem
#         for item in order.items.all():  # items هو related_name في OrderItem
#             product = item.product
#             product.stock += item.quantity
#             product.save()
        
#         # تغيير حالة الطلب
#         order.order_status = OrderStatus.CANCELLED
#         order.save()
    
#     serializer = OrderSerializer(order)
#     return Response({'order': serializer.data, 'message': 'Your order annulled successfully'})
