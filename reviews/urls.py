

from django.urls import path
from . import views

urlpatterns = [
    path("reviews/add/",views.add_review,name='add_review' ),
    path("reviews/update/<int:pk>",views.update_review,name='update_review' ),
    path("reviews/delete/<int:pk>",views.delete_review,name='delete_review' ),
   
    

]

