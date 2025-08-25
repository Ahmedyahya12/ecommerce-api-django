# my_app/signals.py
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Sum, Count, Avg
from catalog.models import ProductRating
from reviews.models import Review


def update_product_rating(product):
    reviews = product.reviews.all()

    summary_data = reviews.aggregate(
        total_rating=Sum('rating'),
        average_rating=Avg('rating'),
        total_ratings=Count('rating')
    )

    product_rating, created = ProductRating.objects.get_or_create(product=product)
    product_rating.average_rating = summary_data['average_rating'] or 0
    product_rating.total_reviews = summary_data['total_ratings'] or 0
    product_rating.save()


@receiver(post_save, sender=Review)
def update_product_rating_on_save(sender, instance, created, **kwargs):
    update_product_rating(instance.product)



@receiver(post_delete, sender=Review)
def update_product_rating_on_delete(sender, instance, **kwargs):
    update_product_rating(instance.product)
