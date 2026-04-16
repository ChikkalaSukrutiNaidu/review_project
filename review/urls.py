from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_review, name='add_review'),
    path('display/', views.display_reviews, name='display_reviews'),
]